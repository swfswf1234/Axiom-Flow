"""
模块职责：验证活跃文档入口、目录边界、计划归档和 Agent 协议保持单一。
设计关联（DesignRef）：docs/standards/doc-governance.md
实现状态：Current
被测代码：README.md、AGENTS.md、docs、pyproject.toml
守护面：文档结构与导航
失效后果：文档目录边界、index 入口、README/AGENTS 结构或依赖安装单一来源被破坏
"""

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
DOCUMENT_DIRECTORIES = (
    "architecture",
    "design",
    "adr",
    "standards",
    "guides",
    "plans",
    "trackers",
    "history",
)
ACTIVE_GUIDES = {"index.md", "development.md", "operations.md", "local-dev.md"}
HISTORY_DIRECTORIES = {"adr", "baselines", "design", "plans", "v1-20260814"}
RETAINED_2026_07_PLANS = {
    "2026-07-v02-first-loop.md",
    "2026-07-v03-architecture-rebuild.md",
    "2026-07-v03-result-workbench-storage.md",
    "2026-07-v03-rudin-scan-ingestion.md",
    "2026-07-evaluation-regression-baseline.md",
    "2026-07-local-data-reset.md",
    "2026-07-document-centric-evaluation.md",
    "2026-07-evaluation-assessment-workspace.md",
    "2026-07-isolated-evaluation-runtime.md",
    "2026-07-rudin-engineering-chain-trial.md",
    "index.md",
}


def test_document_directories_use_explicit_index_entrypoints():
    assert (DOCS / "index.md").is_file()
    for directory in DOCUMENT_DIRECTORIES:
        assert (DOCS / directory / "index.md").is_file(), directory
    assert not (DOCS / "templates").exists()
    assert not list(DOCS.rglob("README.md"))


def test_root_agents_is_the_only_active_agent_protocol():
    assert (ROOT / "AGENTS.md").is_file()
    assert not (DOCS / "agents_read.md").exists()
    assert not list(DOCS.glob("agents*.md"))


def test_active_architecture_and_guides_use_stable_names():
    versioned = []
    for directory in (DOCS / "architecture", DOCS / "guides"):
        versioned.extend(path for path in directory.glob("*.md") if path.stem.startswith(("v0", "v1")))
    assert not versioned


def test_guides_are_three_human_handbooks_and_an_index():
    guide_names = {path.name for path in (DOCS / "guides").glob("*.md")}
    assert guide_names == ACTIVE_GUIDES

    index = (DOCS / "guides" / "index.md").read_text(encoding="utf-8")
    assert "development.md" in index
    assert "operations.md" in index
    assert "local-dev.md" in index
    assert "testing.md" not in index

    operations = (DOCS / "guides" / "operations.md").read_text(encoding="utf-8")
    todo = (DOCS / "trackers" / "todo.md").read_text(encoding="utf-8")
    completed = (DOCS / "trackers" / "completed.md").read_text(encoding="utf-8")
    assert "scripts/image-model" in operations
    # 关闭任务原子迁移 completed.md；todo 仅保留未关闭工作（MODEL-001 轮清理 V2-001）
    assert "V2-001" in completed and "WSL 容器基建" in completed
    assert "V2-001" not in todo
    assert "WSL" in operations


def test_history_retains_only_auditable_evidence():
    history = DOCS / "history"
    directories = {path.name for path in history.iterdir() if path.is_dir()}
    assert directories == HISTORY_DIRECTORIES
    assert not (history / "guides").exists()
    assert not (history / "2026-07-mineru-baseline").exists()

    baselines = {path.name for path in (history / "baselines").glob("*") if path.is_file()}
    assert baselines == {"index.md", "v01-mineru.md"}
    baseline = (history / "baselines" / "v01-mineru.md").read_text(encoding="utf-8")
    assert "Git 锚点：`6cc4129`" in baseline
    assert "git show 6cc4129:docs/architecture.md" in baseline

    snapshot = {path.name for path in (history / "v1-20260814").iterdir() if path.is_dir()}
    assert snapshot == {"adr", "design", "architecture", "standards", "plans", "guides", "trackers"}

    month = history / "plans" / "2026-07"
    retained = {path.name for path in month.glob("*.md")}
    assert retained == RETAINED_2026_07_PLANS
    index = (month / "index.md").read_text(encoding="utf-8")
    for anchor in ("4961cfa", "be7ec34", "a6ec4e0"):
        assert f"`{anchor}`" in index

def test_root_readme_serves_qed_operators_and_new_developers():
    content = (ROOT / "README.md").read_text(encoding="utf-8")
    for required in (
        "后端解析组件",
        "PDF（教材、习题集等数学文档）",
        "## 核心能力",
        "## 技术栈",
        "## 能力边界",
        "## 快速启动",
        "## 典型流程",
        "AGENTS.md",
        "docs/index.md",
    ):
        assert required in content
    assert "事实优先级" not in content
    assert "设计状态：" not in content


def test_docs_index_only_navigates_document_areas():
    content = (DOCS / "index.md").read_text(encoding="utf-8")
    for required in (
        "architecture/index.md",
        "design/index.md",
        "adr/index.md",
        "guides/index.md",
        "plans/index.md",
        "trackers/index.md",
        "standards/index.md",
        "history/index.md",
    ):
        assert required in content
    assert "```mermaid" not in content
    assert "```powershell" not in content
    assert " passed" not in content
    assert "GitHub Actions" not in content


def test_agents_routes_tasks_problems_and_completion():
    content = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for required in (
        "## 快速开始",
        "## 任务路由",
        "## 问题定位",
        "## 事实来源与决策",
        "## 完成检查",
        "docs/architecture/code-map.md",
        "docs/index.md",
        "docs/trackers/todo.md",
        "docs/standards/code-standards.md",
        "docs/standards/storage-conventions.md",
        "docs/guides/local-dev.md",
        "tests/contract/test_architecture_documents.py",
        "tests/contract/test_design_documents.py",
        "docs/guides/development.md",
        "docs/guides/operations.md",
    ):
        assert required in content


def test_dependency_install_entrypoints_have_one_source():
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    development_guide = (DOCS / "guides" / "development.md").read_text(encoding="utf-8")

    assert "dev" in pyproject["project"]["optional-dependencies"]
    assert not (ROOT / "requirements.txt").exists()
    assert not (ROOT / "requirements-dev.txt").exists()
    assert 'pip install -e ".[dev]"' in development_guide
    assert "requirements.txt" not in (ROOT / "README.md").read_text(encoding="utf-8")
    assert "requirements-dev.txt" not in development_guide
