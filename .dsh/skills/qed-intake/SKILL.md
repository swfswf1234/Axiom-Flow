---
name: qed-intake
description: Use when starting any task in Axiom-Flow — reads required docs, classifies the change level (变更分级), sets up todo/plans before coding. Trigger on 接任务, 任务开始, 定级, 立项.
---

# QED 任务进场（读必读 → 定级 → 立项）

任务动手前的统一入口。**未定级不实施**；无法判定时询问用户。登记与收口细则以当前仓库 `AGENTS.md` 标准映射中的开发指南、todo 与文档治理为准。

## 1. 读必读文档

读当前仓库 `AGENTS.md`，按其「标准映射」表定位并阅读：项目状态快照、本地环境、文档治理、任务分类与计划准入，以及本任务涉及的 `architecture/` 文档与模块映射（code-map）。

## 2. 定级

按 `AGENTS.md`「变更分级与边界」表判定变更对象属于大修改 / 阻止项 / 小修改 / 先立 ADR / 豁免；判据只在该表，本技能不复述。无法判定或涉及改判任务归属时问用户。

- **形态不清先做 prior-art**：研究成熟项目后产出设计提案交用户裁决，不直接落码；探索结论先入 `design/` 或 ADR。

## 3. 立项

1. **先找承载再新建**：能在既有任务和计划内增加工作项就不加行；A 类不新增 todo 或独立计划。
2. **一任务一行一计划**：B/C/D 类任务在 todo 建唯一任务行，并直接指向唯一 `../plans/*.md`；长期任务同样各有计划。每份活跃计划只由一枚任务承载。
3. 列语义、列界、禁词与状态枚举以 todo「规则」节为准；任务状态用 `Open / In Progress / Blocked`，计划状态用 `Accepted / In Progress / Blocked`，两者不强制相等。
4. 执行进展、裁决与证据写入计划的「过程与证据」节，不写回 todo。
5. 跨项目需求按标准映射「跨项目协作」登记承接与回执口径，只按本地成功标准关闭。
6. 豁免级直接实施，以差异与验证记录承接。

定级与立项完成后进入实现（`qed-implement`）。

## 指针

- 任务分类、计划契约与并发：开发指南；台账 schema 与状态：todo；关闭与归档：文档治理。
- 决策背景见 ADR 0022；被吸收的旧 ADR 只作历史解释。
- 机械守护：`tests/contract/test_tracker_governance.py`、`tests/contract/test_plan_governance.py`。
- **工作区边界**：本仓库是 agent 唯一合法工作区；QED-Engine 根仓库与 QED-Tracker 一律只读，禁止任何文件或 git 写入。
