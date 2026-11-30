---
name: qed-closeout
description: Use when a QED task is implemented and gates pass — runs the full gate, closes the plan (Retain/Delete), moves todo to completed.md, and syncs design/architecture docs. Trigger on 收尾, 关闭任务, 任务完成, 收口.
---

# QED 任务收尾（门禁 → 关闭 → 同步）

声称完成前必须有本次会话内新鲜、完整的验证输出；本技能负责流程性收尾。关闭判定与归档条件以标准映射「文档治理」为准。

## 1. 门禁全绿

运行当前仓库 `AGENTS.md`「标准映射」表中「开发/联调门禁」对应指南的全部命令，保留真实输出。本仓库无远端 CI，本地门禁是唯一门禁；DSH 缓存目录不可写时按本地环境指南规避，不改仓库权限。

## 2. 逐条对照关闭

1. 打开 todo 任务行的成功标准，把每条达成证据写入承载计划的「过程与证据」节。
2. 关闭结果与证据要求按文档治理执行；不自行改判任务归属。
3. Retain/Delete 按文档治理执行，两态均更新 todo、completed 与 plans/index；未指定时只给建议，不自行删除。
4. 长期任务不因一轮工作完成而自动关闭。

## 3. 台账与文档同步

- 普通任务按固定顺序收口：计划写结论 → todo 判定并移出 → completed 六列历史账 → plans/index 登记 → project-status 按需刷新 → 全量门禁。
- 涉及模块的 architecture、design 与 code-map 同步以文档治理和 code-map 为准。
- 跨项目支持任务只按本地成功标准关闭，不把对方排期写成本项目前置。

## 4. 跨项目回执

跨项目任务向需求方回执：本仓库提交号、门禁输出与联调结果；承接与回执规则见标准映射「跨项目协作」。

## 5. git

未获用户明确要求不提交、不推送、不打标签。分支规则以 `AGENTS.md` 为准。
