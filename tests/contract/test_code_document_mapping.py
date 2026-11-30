"""
模块职责：守护 code-map 登记的唯一性、映射目标有效性与活跃文档元数据。
设计关联（DesignRef）：docs/standards/doc-governance.md
实现状态：Current
被测代码：docs/architecture/code-map.md、docs/design、docs/architecture
守护面：代码与文档映射
失效后果：code-map 登记重复、映射指向不存在的模块/文档/测试，或活跃文档元数据缺失时追溯断裂
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CODE_MAP = ROOT / "docs" / "architecture" / "code-map.md"
ACTIVE_DOCUMENTS = [
    ROOT / "docs" / "design" / "parsing-pipeline.md",
    ROOT / "docs" / "design" / "parsing-management.md",
    ROOT / "docs" / "design" / "model-integration.md",
    ROOT / "docs" / "design" / "knowledge-analysis.md",
    ROOT / "docs" / "architecture" / "overview.md",
    ROOT / "docs" / "architecture" / "api-contracts.md",
    ROOT / "docs" / "architecture" / "database-design.md",
]
PATH_CELL = re.compile(r"`([^`]+)`")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
DOC_REFERENCE = re.compile(r"docs/[^\s`)\]|，、（]+\.md")


def _table_rows(heading: str) -> list[list[str]]:
    """取 `### <heading>` 表格里以 `| ` 开头的数据行（跳过表头与分隔行）。"""
    lines = CODE_MAP.read_text(encoding="utf-8").splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if line == f"### {heading}")
    except StopIteration:  # pragma: no cover - 骨架守护负责报缺段
        return []
    rows: list[list[str]] = []
    for line in lines[start + 1 :]:
        if line.startswith("### ") or line.startswith("## "):
            break
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2 or set(cells[0]) <= {"-", ":"} or cells[0].startswith("路径"):
            continue
        rows.append(cells)
    return rows


def test_managed_module_paths_are_unique_and_exist() -> None:
    rows = _table_rows("受管模块")
    assert rows, "code-map 未登记任何受管模块"
    paths = [PATH_CELL.findall(row[0])[0] for row in rows]
    assert len(paths) == len(set(paths)), f"模块路径重复：{paths}"
    for path in paths:
        assert (ROOT / path.rstrip("/")).exists(), f"code-map 指向不存在的模块：{path}"


def _resolved_references(cell: str) -> list[Path]:
    """从单元格里抽出文档引用（字面 `docs/**.md` 或相对链接），解析为仓库内绝对路径。"""
    references: set[Path] = set()
    for literal in DOC_REFERENCE.findall(cell):
        references.add((ROOT / literal).resolve())
    for link in LINK.finditer(cell):
        target = link.group(2)
        if target.startswith(("http://", "https://", "#")):
            continue
        references.add((CODE_MAP.parent / target).resolve())
    return sorted(references)


def test_mapped_document_references_exist_and_are_active() -> None:
    """「事实源」列引用的文档必须真实存在，且不得指向历史区。"""
    references: list[Path] = []
    for row in _table_rows("受管模块"):
        references.extend(_resolved_references(" ".join(row)))
    assert references, "code-map 未引用任何文档事实源"
    for path in references:
        relative = path.relative_to(ROOT).as_posix()
        assert not relative.startswith("docs/history/"), relative
        assert path.is_file(), f"事实源文档不存在：{relative}"


def test_mapped_test_references_exist() -> None:
    """「关联测试」列指向的测试文件必须在地面上存在（映射表不得指向不存在的回归面）。"""
    checked = 0
    for row in _table_rows("受管模块"):
        for token in PATH_CELL.findall(row[-1]):
            token = token.strip()
            if not token.startswith("tests/"):
                continue
            checked += 1
            assert (ROOT / token).is_file(), f"关联测试不存在：{token}（{row[0]}）"
    assert checked, "code-map 未登记任何关联测试"


def test_unmanaged_paths_exist() -> None:
    rows = _table_rows("路径边界")
    assert rows, "路径边界未登记任何路径"
    for row in rows:
        if "根仓库" in " ".join(row):  # 根仓库侧路径不在本工作区，只登记不校验
            continue
        for path in PATH_CELL.findall(row[0]):
            candidate = path.split("（")[0].rstrip("/")
            if not candidate:
                continue
            assert (ROOT / candidate).exists(), f"路径边界指向不存在的路径：{candidate}"


def test_unmanaged_heading_guard_detects_renamed_section(tmp_path: Path) -> None:
    """失败自证：标题漂移必须让路径存在性守护报错，而不是静默跳过空表。"""
    document = tmp_path / "code-map.md"
    document.write_text(CODE_MAP.read_text(encoding="utf-8"), encoding="utf-8")
    document.write_text(
        document.read_text(encoding="utf-8").replace("### 路径边界", "### 非受管配置", 1),
        encoding="utf-8",
    )
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr("tests.contract.test_code_document_mapping.CODE_MAP", document)
        with pytest.raises(AssertionError, match="路径边界"):
            test_unmanaged_paths_exist()


def _module_row_for(path: str) -> list[str]:
    return next(row for row in _table_rows("受管模块") if row[0].strip("`").rstrip("/") == path)


def _design_refs(source: str) -> set[str]:
    marker = next((line for line in source.splitlines() if "设计关联（DesignRef）" in line), "")
    return set(re.findall(r"docs/[^\s`)\]|，、（]+\.md", marker))


def test_filesystem_modules_are_covered_by_exact_or_directory_mapping() -> None:
    """文件系统 → code-map 反向扫描：每个业务 Python 文件必须被文件行或目录行覆盖。"""
    rows = _table_rows("受管模块")
    mapped = [row[0].strip("`") for row in rows]
    uncovered: list[str] = []
    for path in sorted((ROOT / "src" / "axiom_flow").rglob("*.py")):
        relative = path.relative_to(ROOT).as_posix()
        if path.name in {"__init__.py", "__main__.py"}:
            continue
        covered = relative in {item.rstrip("/") for item in mapped} or any(
            candidate.endswith("/") and relative.startswith(candidate) for candidate in mapped
        )
        if not covered:
            uncovered.append(relative)
    assert not uncovered, f"文件系统模块未登记：{uncovered}"


def test_reverse_coverage_guard_detects_unmapped_module() -> None:
    """失败自证：临时新模块不在映射表时必须被反向扫描抓到。"""
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(Path, "rglob", lambda self, pattern: [self / "unmapped.py"])
        with pytest.raises(AssertionError, match="unmapped.py"):
            test_filesystem_modules_are_covered_by_exact_or_directory_mapping()


def test_file_headers_declare_exact_mapped_design_references() -> None:
    """精确文件行 ↔ DesignRef 双向对账；目录行不冒充逐文件文件头声明。"""
    for row in _table_rows("受管模块"):
        token = row[0].strip("`")
        path = ROOT / token.rstrip("/")
        if not path.is_file() or path.suffix != ".py":
            continue
        header = path.read_text(encoding="utf-8").split('"""', 2)[1]
        assert "设计关联（DesignRef）" in header, f"缺少 DesignRef：{token}"
        mapped_refs = {path.relative_to(ROOT).as_posix() for path in _resolved_references(" ".join(row[1:4]))}
        assert _design_refs(header) == mapped_refs, (
            f"DesignRef 与映射不一致：{token}"
        )


def test_design_reference_guard_detects_old_filename(tmp_path: Path) -> None:
    """失败自证：旧文件名残留在 DesignRef 时必须触发精确对账失败。"""
    row = _module_row_for("src/axiom_flow/api/admin.py")
    source = (ROOT / row[0].strip("`")).read_text(encoding="utf-8")
    mutated = source.replace("docs/architecture/api-contracts.md", "docs/architecture/api.md", 1)
    assert mutated != source

    source_path = tmp_path / row[0].strip("`")
    source_path.parent.mkdir(parents=True)
    source_path.write_text(mutated, encoding="utf-8")
    code_map = tmp_path / "docs" / "architecture" / "code-map.md"
    code_map.parent.mkdir(parents=True)
    code_map.write_text(
        "### 受管模块\n\n"
        "| 模块 | 层 | 职责 | 事实源 | 测试 |\n"
        "| --- | --- | --- | --- | --- |\n"
        f"| `{row[0]}` | 运维接口层 | 临时变异 | docs/architecture/api-contracts.md | `tests/contract/test_api_v1_contract.py` |\n",
        encoding="utf-8",
    )
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr("tests.contract.test_code_document_mapping.ROOT", tmp_path)
        patch.setattr("tests.contract.test_code_document_mapping.CODE_MAP", code_map)
        with pytest.raises(AssertionError, match="DesignRef 与映射不一致"):
            test_file_headers_declare_exact_mapped_design_references()


def test_active_documents_declare_metadata_by_genre() -> None:
    for document in ACTIVE_DOCUMENTS:
        content = document.read_text(encoding="utf-8")
        if document.parent.name == "architecture":
            assert "设计状态：" in content, document
            assert "关联文档：" in content, document
            for forbidden in ("确认状态：", "实现状态：", "最后更新：", "关联代码：", "关联测试：", "关联 ADR："):
                assert forbidden not in content, f"{document}: {forbidden}"
        else:
            assert "关联代码：" in content, document
            assert "关联测试：" in content, document
            assert "关联 ADR：" in content, document
