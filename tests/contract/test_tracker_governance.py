"""
模块职责：验证任务 ID、统一七列任务台账（含父任务列）、中文状态、唯一计划承载、列界、关闭证据与薄 tracker 保持一致。
设计关联（DesignRef）：docs/trackers/todo.md、docs/standards/doc-governance.md、
docs/guides/development.md、docs/adr/0022-governance-standards-and-trackers-convergence.md
实现状态：Current
被测代码：docs/trackers、docs/plans
守护面：计划与任务治理
失效后果：任务 ID 复用、承载漂移、状态口径混用、台账行膨胀或 tracker 职责越界
"""

import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRACKERS = ROOT / "docs" / "trackers"
PLANS = ROOT / "docs" / "plans"
TASK_ID = re.compile(r"[A-Z][A-Z0-9]*-\d{1,3}")
PLAN_LINK = re.compile(r"^\[(?P<title>[^]]+)]\(\.\./plans/(?P<path>[^)]+\.md)\)")
PLAN_REF = re.compile(r"\.\./plans/([^\s)]+\.md)")
TODO_STATUSES = {"待开始", "进行中", "待验收", "Blocked"}
PLAN_STATUSES = {"Accepted", "In Progress", "Blocked"}
PLAN_STATUS_TO_TODO = {
    "Accepted": "待开始",
    "In Progress": "进行中",
    "Blocked": "Blocked",
}
TERMINAL_STATUSES = {"Completed", "Cancelled", "Superseded"}
CLOSE_RESULTS = {"Achieved", "Rejected", "Partial", "Not Applicable"}
TODO_COLUMNS = ("ID", "类别", "优先级", "状态", "父任务", "任务描述", "成功标准")
SUCCESS_LIMIT = 80
ROW_COLUMNS = ("任务描述", "成功标准")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
DATE_LIKE = re.compile(r"\d{4}-\d{2}-\d{2}")
MARKDOWN_LINK = re.compile(r"\[[^\]]*]\([^)]+\)")
POINTER_SEPARATORS = re.compile(r"[\s、,，；;]+")
POINTER_LINKS_EXACT = 1
SUCCESS_BANNED = ("门禁", "收口", "全绿", "成文")
SUCCESS_BANNED_RE = re.compile(r"S\d+~S\d+")
TASK_LIMIT = 600
TASK_BANNED = ("已执行", "已落地", "已完成", "当前在", "进度＝", "已了结", "待裁")
TASK_BANNED_RE = re.compile(r"裁决[①-⑳]")
ACTIVE_CATEGORIES = {"核心任务", "普通任务", "修复任务", "长期任务"}
UNSTARTED_DIRECTIONS = ("知识图谱", "学习交互闭环")
STARTED_DIRECTIONS = ("Milvus", "数学解析器")


def _rows_from(
    lines: list[str], header: str, columns: tuple[str, ...]
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for index, line in enumerate(lines):
        if line != header:
            continue
        for row_line in lines[index + 2 :]:
            if not row_line.startswith("|"):
                break
            cells = [cell.strip() for cell in row_line.strip().strip("|").split("|")]
            assert len(cells) == len(columns), row_line
            rows.append(dict(zip(columns, cells, strict=True)))
    return rows


def _table(path: Path, columns: tuple[str, ...]) -> list[dict[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = f"| {' | '.join(columns)} |"
    return _rows_from(lines, header, columns)


def _field(content: str, name: str) -> str:
    matches = re.findall(rf"^{re.escape(name)}：(.*)$", content, re.MULTILINE)
    assert len(matches) == 1, f"{name} 必须恰好出现一次"
    return matches[0].strip()


def _todo_rows() -> list[dict[str, str]]:
    return _table(TRACKERS / "todo.md", TODO_COLUMNS)


def _completed_rows() -> list[dict[str, str]]:
    return _table(
        TRACKERS / "completed.md",
        ("日期", "ID", "任务", "终态", "关闭结果", "证据"),
    )


def test_tracker_directory_has_exact_governed_files_and_index_links():
    assert {path.name for path in TRACKERS.glob("*.md")} == {
        "index.md",
        "roadmap.md",
        "project-status.md",
        "todo.md",
        "completed.md",
    }
    index = (TRACKERS / "index.md").read_text(encoding="utf-8")
    for filename in ("roadmap.md", "project-status.md", "todo.md", "completed.md"):
        assert index.count(f"]({filename})") == 1, filename


def test_project_status_is_a_thin_snapshot_without_execution_facts():
    content = (TRACKERS / "project-status.md").read_text(encoding="utf-8")
    lines = content.splitlines()
    assert len(lines) <= 40
    assert "阶段：" in content
    assert "最后更新：" in content
    for entry in ("todo.md", "completed.md", "docs/goals/8902-axiom-flow.md"):
        assert entry in content, entry
    visible = MARKDOWN_LINK.sub("", content)
    assert not TASK_ID.search(visible)
    assert not re.search(r"\b890[0-3]\b", visible)
    assert not any(line.lstrip().startswith("|") for line in lines)
    assert not re.search(r"\d+\s+(?:passed|failed|skipped)\b", content, re.IGNORECASE)


def test_task_ids_are_stable_unique_and_rows_are_complete():
    todo = _todo_rows()
    completed = _completed_rows()
    ids = [row["ID"] for row in (*todo, *completed)]

    assert todo, "todo.md 缺少七列表头行"
    assert ids
    assert all(TASK_ID.fullmatch(task_id) for task_id in ids)
    assert len(ids) == len(set(ids))
    assert all(all(row.values()) for row in (*todo, *completed))


def test_active_task_ids_use_req_and_categories_are_confirmed():
    rows = _todo_rows()
    core_long_ids = {r["ID"] for r in rows if r["类别"] in {"核心任务", "长期任务"}}
    for row in rows:
        assert row["ID"].startswith("REQ-"), f"{row['ID']}: 活跃任务必须使用 REQ-NNN"
        assert row["类别"] in ACTIVE_CATEGORIES, f"{row['ID']}: 未知类别 {row['类别']}"
        parent = row["父任务"]
        if row["类别"] == "普通任务":
            # 跨项目请求承接行（描述含「请求接收」）允许父任务列为 —，否则指向本仓核心/长期父任务
            if parent != "—":
                assert parent in core_long_ids, f"{row['ID']}: 父任务 {parent} 未注册或不是核心/长期"
            else:
                assert "请求接收" in row["任务描述"], f"{row['ID']}: 普通任务缺父任务须为请求承接豁免行"
        else:
            assert parent == "—", f"{row['ID']}: 核心/修复/长期任务父任务列须为 —"


def test_todo_task_sections_follow_main_ordinary_longterm_order():
    lines = (TRACKERS / "todo.md").read_text(encoding="utf-8").splitlines()
    main_positions = [index for index, line in enumerate(lines) if line.startswith("## 当前主轮：")]
    ordinary_positions = [index for index, line in enumerate(lines) if line.startswith("## 普通任务轮：")]
    longterm_positions = [index for index, line in enumerate(lines) if line == "## 长期任务"]
    rules_position = lines.index("## 规则")
    assert main_positions and len(ordinary_positions) == len(longterm_positions) == 1
    assert max(main_positions) < ordinary_positions[0] < longterm_positions[0] < rules_position


def test_todo_uses_task_status_vocabulary_only():
    for row in _todo_rows():
        assert row["状态"] in TODO_STATUSES, f"{row['ID']}: {row['状态']}"


def test_active_plans_are_carried_by_exactly_one_req_row():
    plan_carriers: dict[str, list[dict[str, str]]] = {}
    for row in _todo_rows():
        link = PLAN_LINK.match(row["任务描述"])
        assert link, f"{row['ID']}: 任务描述必须以主计划链接开头承载计划"
        plan_carriers.setdefault(link.group("path"), []).append(row)

    plan_files = {path.name: path for path in PLANS.glob("*.md") if path.name != "index.md"}
    assert set(plan_carriers) == set(plan_files)
    for filename, rows in plan_carriers.items():
        assert len(rows) == 1, f"{filename}: 活跃计划必须且只能由一枚 REQ 行承载"
        row = rows[0]
        content = plan_files[filename].read_text(encoding="utf-8")
        plan_status = _field(content, "状态")
        assert plan_status in PLAN_STATUSES, filename
        assert PLAN_STATUS_TO_TODO[plan_status] == row["状态"] or (
            row["状态"] == "待验收" and plan_status == "In Progress"
        ), f"{row['ID']}: todo 状态 {row['状态']} 与计划状态 {plan_status} 不映射"
        tracker = _field(content, "关联 Tracker")
        assert "docs/trackers/todo.md" in tracker
        assert row["ID"] in tracker


def _expand_ids(text: str) -> set[str]:
    ids = set(TASK_ID.findall(text))
    for match in re.finditer(r"([A-Z][A-Z0-9]*)-(\d+(?:/\d+)+)", text):
        prefix, numbers = match.group(1), match.group(2).split("/")
        ids.update(f"{prefix}-{number}" for number in numbers)
    return ids


def test_task_column_is_scope_only_and_bounded():
    for row in _todo_rows():
        cell = MARKDOWN_LINK.sub("", row["任务描述"]).strip("— \t")
        assert len(cell) <= TASK_LIMIT, f"{row['ID']}: 任务描述 {len(cell)} 字超界（范围列表应留壳内）"
        hits = [word for word in TASK_BANNED if word in cell]
        assert not hits, f"{row['ID']}: 任务描述含进度措辞 {hits}（进度只写承载文档）"
        assert not TASK_BANNED_RE.search(cell), f"{row['ID']}: 任务描述引用裁决序号（裁决史只写承载文档）"


def test_success_criteria_are_concrete_and_bounded():
    for row in _todo_rows():
        cell = row["成功标准"]
        assert len(cell) <= SUCCESS_LIMIT, f"{row['ID']}: {len(cell)} 字超界"
        hits = [word for word in SUCCESS_BANNED if word in cell]
        assert not hits, f"{row['ID']}: 成功标准含验收流程措辞 {hits}"
        assert not SUCCESS_BANNED_RE.search(cell), f"{row['ID']}: 成功标准引用壳内 S 判据区间"


def test_pointer_column_is_a_single_document_link():
    for row in _todo_rows():
        assert not MARKDOWN_LINK.findall(row["成功标准"]), f"{row['ID']}: 成功标准列不得含链接"
        assert not MARKDOWN_LINK.findall(row["父任务"]), f"{row['ID']}: 父任务列不得含链接"
        links = MARKDOWN_LINK.findall(row["任务描述"])
        assert len(links) == POINTER_LINKS_EXACT, (
            f"{row['ID']}: 任务描述链接数 {len(links)}，一任务只有一个主计划链接"
        )
        assert PLAN_LINK.match(row["任务描述"]), f"{row['ID']}: 唯一链接须位于任务描述开头"


def test_rows_are_date_free_and_plan_carrier_reference_registered():
    for row in _todo_rows():
        for column in ROW_COLUMNS:
            stripped = MARKDOWN_LINK.sub("", row[column])
            assert not DATE_LIKE.search(stripped), f"{row['ID']}: {column} 列含日期字面量"
        refs = PLAN_REF.findall(row["任务描述"])
        for ref in refs:
            path = PLANS / ref
            assert path.exists(), f"{row['ID']}: 承载计划不存在 {ref}"
            content = path.read_text(encoding="utf-8")
            tracker_ids = _expand_ids(_field(content, "关联 Tracker"))
            assert row["ID"] in tracker_ids, f"{row['ID']}: 承载计划未登记本行"


def test_completed_rows_have_terminal_state_result_date_and_evidence():
    completed = _completed_rows()
    assert completed, "completed.md 缺少六列表头行"
    for row in completed:
        date.fromisoformat(row["日期"])
        assert row["终态"] in TERMINAL_STATUSES
        assert row["关闭结果"] in CLOSE_RESULTS
        assert row["证据"] not in {"—", "-"}


def test_roadmap_contains_only_unstarted_directions_without_execution_links():
    roadmap = TRACKERS / "roadmap.md"
    content = roadmap.read_text(encoding="utf-8")
    assert content.strip()
    todo = (TRACKERS / "todo.md").read_text(encoding="utf-8")
    completed = (TRACKERS / "completed.md").read_text(encoding="utf-8")
    started_tasks = todo + completed
    for direction in UNSTARTED_DIRECTIONS:
        assert direction in content, direction
    for direction in STARTED_DIRECTIONS:
        assert direction in started_tasks, direction
        assert direction not in content, direction
    assert not TASK_ID.search(content)
    assert not re.search(r"\b(?:Open|In Progress|Blocked|Accepted)\b", content)
    assert "| 状态 |" not in content
    assert not re.search(r"^\s*[-*]\s+\[[ xX]]", content, re.MULTILINE)
    for execution_link in ("todo.md", "completed.md", "../plans/", "docs/plans/"):
        assert execution_link not in content, execution_link
