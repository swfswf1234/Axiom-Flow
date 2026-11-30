---
name: qed-closeout
description: Use when a QED task is implemented and gates pass — runs the full gate, closes the plan (Retain/Delete), moves todo to completed.md, and syncs design/architecture docs. Trigger on 收尾, 关闭任务, 任务完成, 收口.
---

# QED 任务收尾（门禁 → 关闭 → 同步）

声称完成前先调用 `verification-before-completion`，本技能负责流程性收尾。

## 1. 门禁全绿

运行当前仓库 `AGENTS.md`「标准映射」表中「开发/联调门禁」对应指南的全部命令，保留真实输出。

## 2. 逐条对照关闭

按标准映射「文档治理」的归档与删除节：

- **Retain**：计划归档到 `history/plans/`，保留不可替代的裁决、迁移或运行证据。
- **Delete**：事实已进入固定文档或 tracker 且 Git 锚点有效后，经用户确认删除计划壳。
- 两态均更新 todo 与 completed，并在 `plans/index.md` 登记去向；未指定时只给建议，不自行删除。

## 3. 台账与文档同步

1. **结论先写承载文档**：逐项证据写入计划的「过程与证据」节。
2. **判定与移出 todo**：按成功标准逐条判定后，从 todo 原子移除已关闭任务行。
3. **迁移 completed.md**：写入六列历史账中的关闭结果与证据。
4. **plans/index.md 登记**：记录 Retain/Delete 去向。
5. **按需刷新快照与门禁**：只在阶段、主线或服务状态变化时刷新 project-status，再运行全量门禁。

长期任务不因一轮工作完成而自动关闭；普通任务才按上述顺序迁移。涉及模块的 architecture、design 与 code-map 同步要求以文档治理和 code-map 为准。

## 4. 跨项目回执

跨项目任务向需求方回执：本仓库提交号、门禁输出与联调结果；只验收本地交付物，不把对方排期写成本项目关闭前置。

## 5. git

未获用户明确要求不提交、不推送、不打标签。
