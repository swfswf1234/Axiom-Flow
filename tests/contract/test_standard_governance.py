"""
模块职责：验证六份标准、统一元数据、纯导航索引、AGENTS 路由与双端技能骨架保持一致。
设计关联（DesignRef）：docs/standards/doc-governance.md、docs/guides/development.md
实现状态：Current
被测代码：docs/standards、AGENTS.md、.qoder/skills、.dsh/skills
守护面：标准治理
失效后果：标准目录边界、统一元数据或索引导航发生漂移
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STANDARDS = ROOT / "docs" / "standards"
STANDARD_INDEX = STANDARDS / "index.md"
STANDARD_FILES = {
    "doc-governance.md",
    "adr-governance.md",
    "code-standards.md",
    "storage-conventions.md",
    "testing.md",
    "cross-project-collaboration.md",
}
UNIFORM_FIELDS = ("状态：Current", "确认状态：", "最后更新：", "治理对象：", "依据：", "关联测试：")


def test_standards_directory_has_only_governed_documents_and_index():
    filenames = {path.name for path in STANDARDS.glob("*.md")}
    assert filenames == {"index.md", *STANDARD_FILES}


def test_every_standard_has_uniform_metadata_and_sections():
    for filename in STANDARD_FILES:
        content = (STANDARDS / filename).read_text(encoding="utf-8")
        assert content.splitlines()[0].startswith("# "), filename
        for field in UNIFORM_FIELDS:
            assert field in content, f"{filename}: 缺少 {field}"
        for section in ("## 目的与边界", "## 强制规则", "## 执行与门禁", "## 变更与取代"):
            assert section in content, f"{filename}: 缺少 {section}"


def test_standards_index_is_navigation_only_and_registers_each_standard_once():
    index = STANDARD_INDEX.read_text(encoding="utf-8")
    for filename in STANDARD_FILES:
        assert index.count(f"]({filename})") == 1, filename
    for normative_section in ("## 目的与边界", "## 强制规则", "## 执行与门禁", "## 变更与取代"):
        assert normative_section not in index


def test_agents_routes_to_all_standard_sources():
    content = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "docs/standards/" in content
    for filename in STANDARD_FILES:
        assert f"docs/standards/{filename}" in content, filename


def test_qoder_and_dsh_governance_skills_share_h2_skeletons():
    for skill in ("qed-intake", "qed-plan", "qed-implement", "qed-closeout"):
        qoder = ROOT / ".qoder" / "skills" / skill / "SKILL.md"
        dsh = ROOT / ".dsh" / "skills" / skill / "SKILL.md"
        qoder_headings = re.findall(r"^## .+$", qoder.read_text(encoding="utf-8"), re.MULTILINE)
        dsh_headings = re.findall(r"^## .+$", dsh.read_text(encoding="utf-8"), re.MULTILINE)
        assert qoder_headings == dsh_headings, skill
