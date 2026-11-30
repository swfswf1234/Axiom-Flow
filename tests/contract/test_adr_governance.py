"""
模块职责：验证 v2 ADR 的活跃/归档集合、元数据、索引、章节与下一编号保持一致。
设计关联（DesignRef）：docs/standards/adr-governance.md
实现状态：Current
被测代码：docs/adr、docs/history/adr/v2
守护面：ADR 治理
失效后果：ADR 编号/元数据/登记/章节或分纪元归档破坏决策追溯
"""

import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ADR_DIR = ROOT / "docs" / "adr"
ARCHIVED_ADR_DIR = ROOT / "docs" / "history" / "adr" / "v2"
ADR_INDEX = ADR_DIR / "index.md"
ADR_FILE = re.compile(r"(?P<id>\d{4})-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)\.md")
INDEX_ENTRY = re.compile(r"\[(?P<id>\d{4})]\((?P<path>[^)]+\.md)\)")
VALID_STATUSES = {"Proposed", "Accepted", "Rejected", "Superseded", "Absorbed"}
REQUIRED_SECTIONS = ("## 背景", "## 决定", "## 后果", "## 取代")
ACTIVE_IDS = {"0001", "0004", "0005", "0007", "0009", "0010", "0015", "0016", "0020", "0022"}
ABSORBED_IDS = {"0002", "0003", "0006", "0008", "0011", "0012", "0013", "0014", "0017", "0018", "0019", "0021"}


def _records(directory: Path) -> dict[str, dict[str, object]]:
    assert directory.is_dir(), directory
    records = {}
    for path in sorted(directory.glob("[0-9][0-9][0-9][0-9]-*.md"), key=lambda p: p.name):
        match = ADR_FILE.fullmatch(path.name)
        assert match, path.name
        adr_id = match.group("id")
        assert adr_id not in records
        content = path.read_text(encoding="utf-8")
        records[adr_id] = {
            "path": path,
            "content": content,
            "status": next(
                line.removeprefix("状态：").strip()
                for line in content.splitlines()
                if line.startswith("状态：")
            ),
        }
    return records


def test_active_and_absorbed_v2_adrs_have_exact_epoch_scoped_sets():
    active = _records(ADR_DIR)
    archived = _records(ARCHIVED_ADR_DIR)
    assert set(active) == ACTIVE_IDS
    assert set(archived) == ABSORBED_IDS
    assert set(active).isdisjoint(archived)
    assert all(record["status"] == "Accepted" for record in active.values())
    assert all(record["status"] == "Absorbed" for record in archived.values())


def test_adr_files_use_stable_ids_and_complete_metadata():
    for records in (_records(ADR_DIR), _records(ARCHIVED_ADR_DIR)):
        for adr_id, record in records.items():
            content = str(record["content"])
            # 归档副本可带 HIST-SUMMARY 注释头；标题仍须紧跟其后且编号与文件名一致。
            body = re.sub(r"\A<!-- HIST-SUMMARY\s+.*?-->\s*", "", content, count=1, flags=re.DOTALL)
            assert body.startswith(f"# ADR {adr_id}：")
            assert record["status"] in VALID_STATUSES
            metadata_fields = ["状态", "最后更新", "关联代码", "关联测试"]
            if record["status"] == "Absorbed":
                metadata_fields.extend(("承接落点", "承接日期"))
            positions = [content.index(f"{name}：") for name in metadata_fields]
            assert positions == sorted(positions), adr_id
            assert content.index("#") < positions[0]


def test_adr_index_registers_active_and_archived_files_once_and_declares_next_id():
    records = {**_records(ADR_DIR), **_records(ARCHIVED_ADR_DIR)}
    content = ADR_INDEX.read_text(encoding="utf-8")
    entries = [(match.group("id"), match.group("path")) for match in INDEX_ENTRY.finditer(content)]

    assert Counter(adr_id for adr_id, _ in entries) == Counter(records.keys())
    assert [adr_id for adr_id, _ in entries] == sorted(records)

    next_id = f"{max(map(int, records)) + 1:04d}"
    assert next_id == "0023"
    assert f"下一个可用编号：{next_id}" in content


def test_active_adrs_declare_current_interpretation_before_background() -> None:
    for adr_id, record in _records(ADR_DIR).items():
        content = str(record["content"])
        assert content.count("## 现行说明") == 1, adr_id
        current = content.index("## 现行说明")
        background = content.index("## 背景")
        assert current < background, adr_id
        assert content[current:background].strip() != "## 现行说明", adr_id


def test_all_v2_adrs_have_required_sections_in_order():
    for records in (_records(ADR_DIR), _records(ARCHIVED_ADR_DIR)):
        for adr_id, record in records.items():
            content = str(record["content"])
            positions = [content.index(section) for section in REQUIRED_SECTIONS]
            assert positions == sorted(positions), adr_id
