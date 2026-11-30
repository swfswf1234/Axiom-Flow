---
name: qed-plan
description: Use when a QED task needs an implementation plan in docs/plans/ — writes the plan following the development and todo contracts (metadata + sections). Trigger on 写计划, 建计划, plans, 实施计划.
---

# QED 实施计划编写

计划格式以当前仓库 `AGENTS.md` 标准映射中的开发指南、todo 与文档治理为准，本技能只给执行步骤与指针。

## 步骤

1. 确认任务已按 `qed-intake` 定级并登记 todo；长期任务同样建立各自长期计划。
2. 活跃计划命名 `YYYY-MM-DD-<slug>.md`，全小写连字符，可选以关联编号开头。
3. 声明必需元数据：`状态`、`任务类型`、`最后更新`、`关联 ADR`、`关联设计`、`关联 Tracker`、`归档判定`。
4. 写入必需章节：目标与成功标准、范围与非目标、前置条件、工作项、验证与验收、回滚、关闭与归档；`Blocked` 另写阻塞证据、恢复条件、责任位置与复核触发点。
5. todo 任务状态用 `Open / In Progress / Blocked`，计划状态用 `Accepted / In Progress / Blocked`；两者不强制相等。
6. 每枚活跃任务直接指向唯一计划，每份活跃计划只由一枚任务承载；计划不复制 todo 的成功标准。

## 指针

- 状态、计划契约、任务分类与并发以开发指南为准；台账字段以 todo 为准；关闭与归档以文档治理为准。
- 执行进展、裁决与取证写入计划的「过程与证据」节，不写回 todo。
- 待评审设计随计划承载，用户确认后按文档治理晋升固定文档。
- 机械防线：`tests/contract/test_tracker_governance.py`、`tests/contract/test_plan_governance.py`；改规则前先改守护并观察红灯。
- 长期任务不因一轮工作完成而自动关闭；Retain/Delete 只按文档治理并经用户确认执行。
