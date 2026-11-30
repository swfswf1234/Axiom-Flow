---
name: qed-intake
description: Use when starting any task in QED-Engine / QED-Tracker / Axiom-Flow — reads required docs, classifies the change level (变更分级), sets up todo/plans before coding. Trigger on 接任务, 任务开始, 定级, 立项.
---

# QED 任务进场（读必读 → 定级 → 立项）

任务动手前的统一入口。**未定级不实施**；无法判定时询问用户。

## 1. 读必读文档

读当前仓库 `AGENTS.md`，按其「标准映射」表定位并阅读：

1. 项目状态快照（现状）
2. 本地环境（环境与命令）
3. 文档治理（文档链路）
4. 任务分类、计划与并发（开发指南）
5. 涉及契约：对应 `architecture/` 文档与模块映射（code-map）

## 2. 定级

按当前仓库 `AGENTS.md`「变更分级与边界」表定级：

- `architecture/` 改动、`design/` 大变更 → 大修改：先建 todo + `plans/` 计划
- `docs/` 目录结构变更 → **默认阻止**，仅用户明确同意且建 todo + 计划后执行
- `design/` 小修/bug → 登记对应长期台账并补设计文档
- 一般小改（措辞/链接/错别字/无行为修正）→ 豁免
- `standards/` 实质规则变更 → 先立 ADR

## 3. 立项

- 读 `docs/trackers/todo.md`，声明本轮操作行；新行必须写得出具体终态。
- 任务分类、计划准入、并发上限与长期任务规则以开发指南为准；台账列语义、列界和禁词以 todo「规则」节为准，本技能不复制。
- B/C/D 类任务登记唯一 todo 行并直接指向唯一 `../plans/*.md`；长期任务同样各有计划。A 类不新增 todo 或独立计划。
- 优先在既有任务和计划内增加工作项，不按轮次重复建壳，也不新增缺陷前缀任务。

- 大修改：按开发指南登记任务并建立计划（见 `qed-plan`）。
- 跨项目需求：按标准映射「跨项目协作」承接登记，只按本地成功标准关闭。
- 豁免级：直接实施，以差异与验证记录承接。

定级与立项完成后进入实现（`qed-implement`）。

## 指针

- 判据正文按当前仓库 `AGENTS.md`「标准映射」定位；本技能不复制规则。
- 机械守护：`tests/contract/test_tracker_governance.py`、`tests/contract/test_plan_governance.py`。
