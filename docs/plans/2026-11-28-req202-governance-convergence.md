# 治理标准与台账事实源收敛

状态：In Progress
任务类型：B
最后更新：2026-11-28
关联 ADR：[ADR 0022](../adr/0022-governance-standards-and-trackers-convergence.md)
关联设计：无（治理规则收敛，不改变业务设计）
关联 Tracker：docs/trackers/todo.md（REQ-202 唯一承载行）
归档判定：Retain（长期任务，随版本持续维护）

## 目标与成功标准

**目标**：把 Axiom-Flow 的工程标准、任务台账、阶段快照、能力路线图与 ADR 归档收敛为单一事实源，减少规则重复、状态页膨胀和长期任务多承载。

**成功标准**：以 `todo.md` 的 REQ-202 行为准；本轮另按 W1~W8 逐项取证，不修改该行冻结判据。

## 范围与非目标

**范围**：

- `docs/standards/` 收敛为六份标准＋index；
- `task-lifecycle.md` 拆分到开发指南、todo 规则与文档治理；
- `local-dev.md` 迁入 guides，通用存储规则独立成标准；
- `docs/trackers/` 明确 todo、completed、project-status、roadmap、index 的职责；
- v2 ADR 的保留、吸收与分纪元归档；
- 文档契约测试、AGENTS、导航、code-map 与技能指针同步。

**非目标**：不改业务代码、API、数据库、真实数据根、根仓库或 QED-Tracker；不执行 git；不关闭仍有效的长期任务。

## 前置条件

1. 用户已确认任务状态采用 `Open / In Progress / Blocked`，`Accepted` 只属于计划。
2. 用户已确认 REQ-204 保持独立，不并入 REQ-202。
3. 用户已确认 v2 被吸收 ADR 归档到 `docs/history/adr/v2/`。
4. 文档契约测试使用 `QED_env` 3.12 与 `PYTHONUTF8=1`，默认不访问公网、数据库或真实数据根。

## 工作项

| 条目 | 内容 | 状态 |
| --- | --- | --- |
| W0 | 建立本计划、REQ-203/204 长期计划与 ADR 0022，固定裁决与实施边界 | 已完成 |
| W1 | 更新文档契约测试，观察六标准、薄 tracker、任务状态与 ADR 集合的预期红灯 | 已完成 |
| W2 | 新建 code-standards、storage-conventions，迁移 local-dev，拆分 task-lifecycle | 已完成 |
| W3 | 压缩 project-status，薄化 roadmap，保留 completed 六列证据账 | 已完成 |
| W4 | 调整长期任务承载，REQ-203/204 改指各自计划 | 已完成 |
| W5 | 归档 12 份被吸收 v2 ADR，9 份保留 ADR 补现行说明 | 已完成 |
| W6 | 同步 AGENTS、guides、索引、code-map、技能与历史索引指针 | 已完成 |
| W7 | 运行定向契约测试、变异复验、全量 pytest 与 ruff | 进行中：契约、变异与 Ruff 通过；pytest 受缺失探针阻断 |
| W8 | 写入过程与证据，保持 REQ-202 长期任务在册 | 已完成 |

## 验证与验收

- 契约测试先红后绿，新守护逐条做变异转红复验；
- `standards/` 精确集合为六份正文＋index，index 不含规范正文；
- `trackers/` 精确集合为五份，project-status 不超过 40 行，roadmap 不含任务 ID、状态或计划链接；
- todo 状态只使用 `Open / In Progress / Blocked`，Accepted 只出现在计划状态；
- 活跃 v2 ADR 与 `docs/history/adr/v2/` 归档集合精确且不与 v0.x/v1 同号文件混存；
- 完整门禁为 `pytest tests -q` 与 `ruff check src tests`，输出留在本计划。

## 回滚

本轮只改文档与文档契约测试。若迁移引入断链或契约误红，按文件逐项恢复本轮变更；不执行 `git reset`、`git clean` 或删除历史证据。ADR 0022 若被新决定取代，按 ADR 治理保留反向关系。

## 关闭与归档

REQ-202 是长期任务，不因本轮实施完成而关闭。W1~W8 完成后本计划保持 `In Progress`，作为后续大版本文档维护的承载；未来用户明确关闭长期任务时再整体迁入 completed 并按 Retain 归档。

## 过程与证据

- 2026-11-28：用户确认三项口径并指示开始执行；定级为 standards 实质规则变更＋文档结构收敛，使用 REQ-202 承载，不新增任务实体。
- 2026-11-28：W0 落笔——新增 Accepted ADR 0022，ADR index 登记活跃/吸收集合并把下一编号改为 0023；todo 将 REQ-199/200/201 改为 Open，七列 schema 与唯一承载规则迁入 todo「规则」；REQ-202/203/204 分别指向三份长期计划；plans/index 删除活跃计划复制表。此时尚未迁移标准与 ADR 文件，契约测试预期存在集合和断链红灯。
- 2026-11-28：W1 先红——五份契约测试定向运行得到 `12 failed, 21 passed in 0.18s`。失败集中在目标结构与现状差异：standards 仍含 task-lifecycle/local-dev 且缺 code/storage；project-status 为 890 行；roadmap 仍引用 REQ；v2 归档目录不存在；guides 尚无 local-dev；AGENTS 未路由新标准。任务状态与计划状态分离的守护已通过，证明新测试能区分两类状态。
- 2026-11-28：W2~W6 落地——六份标准＋index、三份指南＋index与五份 tracker 定型；task-lifecycle 拆分退役，local-dev 迁入 guides；project-status 压至 40 行内，roadmap 只留知识图谱与学习交互闭环两个未立项方向，已立项的 Milvus 与数学解析器由 todo 唯一承载，REQ-204 长期计划继续维护四方向；completed 六列历史未压缩；12 份 v2 ADR 迁入 `history/adr/v2/` 并补承接元数据，10 份活跃 v2 ADR 补现行说明；README、docs/index、history/index、AGENTS、code-map、plans/index 与双端技能指针同步。迁移后的本地 Markdown 链接定向测试通过。
- 2026-11-28：W7 契约与变异复验——`pytest tests/contract -q` 得到 `399 passed, 2 warnings in 54.85s`；18 项治理变异逐项得到 `1 failed`，合计 `18/18 RED-OK`。变异过程中发现 completed 表头删除会退化为空表而通过，已在 `test_completed_rows_have_terminal_state_result_date_and_evidence` 增加六列表头非空断言，随后 M11 按预期转红；临时变异驱动与变异探针文档均已清除。
- 2026-11-28：W7 全量门禁——`pytest tests -q` 得到 `1847 passed, 18 skipped, 19 warnings, 5 errors in 86.95s`。5 项错误均为 `tests/unit/test_wholebook_probe_holder.py` 的 fixture 找不到 `tmp/live_wholebook_req086.py`，其余测试无失败；该缺失文件与本轮文档迁移无调用关系，且生成业务探针超出本轮范围，故未补造。`ruff check src tests` 输出 `All checks passed!`。
- 2026-11-28：独立审查三项 Important 经原文核验后修复——roadmap 移除已立项方向并与 todo 对账；Qoder 端三份治理技能统一到 DSH 既有 H2 骨架；plans/index 移除活跃 REQ ID 与 dry-run 执行事实。三项新增守护先得到 `3 failed in 0.11s`，修复后得到 `3 passed in 0.03s`；全部文档契约更新为 `400 passed, 2 warnings in 82.50s`，`ruff check src tests` 再次输出 `All checks passed!`。
- 2026-11-28：二次独立复审余项修复——plans/index 的关闭登记压缩为四列纯导航表，40 项归档登记逐项核对无丢失；新增表结构与执行细节禁词守护，先红后绿。roadmap 已立项方向的事实源改为 todo＋completed，避免任务关闭后的假红。复验得到 `400 passed, 2 warnings in 87.55s`，`ruff check src tests` 输出 `All checks passed!`；本地 Markdown 链接定向测试通过。全量 pytest 新鲜读数为 `1848 passed, 18 skipped, 19 warnings, 5 errors in 89.07s`，5 项错误仍全部是缺失 `tmp/live_wholebook_req086.py` 的 holder fixture。
- 2026-11-28：W8 收口边界——REQ-202 保持长期 `In Progress`，REQ-203/204 各自计划保持 `Accepted`；本轮不关闭长期任务、不提交 git。W7 的恢复条件：由探针责任线恢复 `tmp/live_wholebook_req086.py`，或经用户批准把 holder 纯逻辑移入受版本控制的测试夹具，然后重跑完整 pytest；在完整门禁转绿前不声称本轮全量门禁通过。
