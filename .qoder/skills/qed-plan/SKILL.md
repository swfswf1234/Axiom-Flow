---
name: qed-plan
description: Use when a QED task needs an implementation plan in docs/plans/ — writes the plan following the development and todo contracts (metadata + sections). Trigger on 写计划, 建计划, plans, 实施计划.
---

# QED 实施计划编写

计划格式以当前仓库 `AGENTS.md`「标准映射」表中的开发指南、todo 与文档治理为准，本技能只给执行步骤，不复制正文。

## 步骤

1. 确认任务已按 `qed-intake` 定级并登记 todo；长期任务同样建立各自长期计划。
2. 活跃计划命名 `YYYY-MM-DD-<slug>.md`，`<slug>` 可选以关联编号开头，全小写连字符。
3. 声明必需元数据：`状态`、`任务类型`、`最后更新`、`关联 ADR`、`关联设计`、`关联 Tracker`、`归档判定`。
4. 写入必需章节：目标与成功标准、范围与非目标、前置条件、工作项、验证与验收、回滚、关闭与归档，并用过程与证据承载日期化进展、裁决和取证。
5. 计划状态只用 `Accepted / In Progress / Blocked`；`Blocked` 必须写阻塞证据、恢复条件、责任位置与复核触发点。
6. todo 的任务状态只用 `Open / In Progress / Blocked`，不与计划状态强制相等；每枚活跃任务直接指向唯一计划，每份活跃计划只由一枚任务承载。

## 指针

- 计划不复制 todo 的冻结成功标准；任务描述、状态和成功标准只在 todo 维护。
- 进度、日期化裁决和门禁证据只写计划的「过程与证据」节，不写回 todo。
- 待评审设计随计划承载；用户确认后按文档治理晋升 `docs/design/` 或并入 `docs/architecture/`。
- 关闭与 Retain/Delete 判定按文档治理执行；长期任务不因一轮工作完成而自动关闭。
