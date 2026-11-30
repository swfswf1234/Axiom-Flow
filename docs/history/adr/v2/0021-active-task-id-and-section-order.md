<!-- HIST-SUMMARY
任务ID：ADR 0021
主题：0021-active-task-id-and-section-order
结论：Archived
关闭日期：2026-11-28
承接文档：docs/trackers/todo.md、docs/adr/0022-governance-standards-and-trackers-convergenc
-->

# ADR 0021：活跃任务编号、主轮顺序与直接承载

状态：Absorbed
最后更新：2026-11-28
关联代码：`docs/trackers/`、`docs/plans/`、`docs/standards/task-lifecycle.md`
关联测试：`tests/contract/test_adr_governance.py`、`tests/contract/test_tracker_governance.py`、`tests/contract/test_plan_governance.py`
承接落点：docs/trackers/todo.md、docs/adr/0022-governance-standards-and-trackers-convergence.md
承接日期：2026-11-28

## 背景

Axiom-Flow 现有活跃台账仍使用 `ARCH-*` 标识主线和支线，并用 `PLAN-*` 镜像行单独登记计划正文；同一主轮因此出现聚合行、支线行和镜像行。长期任务又排在主轮之前，阅读顺序与 QED-Engine 的「当前主轮 → 普通任务轮 → 长期任务」相反。

用户要求与 QED-Engine 对齐：活跃 `ARCH` 封存、统一重新安排编号，并按主轮优先、普通任务轮其次、长期任务最后的顺序组织台账。本次改变活跃编号、任务类别、分区顺序与承载形态，属于治理实质变更。

## 决定

1. **活跃任务统一使用 `REQ-NNN`**：`ARCH-*` 与 `PLAN-*` 退出活跃台账，只保留为历史审计编号。既有稳定 `REQ` 不因归类或分区调整重编号，不新发 `FEAT-*`、`ARCH-*` 或 `PLAN-*` 任务行。
2. **活跃类别固定为四类**：`核心任务 / 普通任务 / 跨项目支持任务 / 长期任务`。核心任务只放当前主轮；普通任务和跨项目支持任务只放普通任务轮；长期任务只放长期任务表。A/B/C/D 风险分类继续与本类别正交。
3. **任务节顺序固定**：`当前主轮 → 普通任务轮 → 长期任务`。主轮按功能命名，不携带任务 ID、状态或滚动记录；规则与路线图导航放在全部任务节之后。
4. **一个活跃计划由一枚 REQ 行直接承载**：核心任务、普通任务与跨项目支持任务的「承载」列直接指向其唯一计划；取消 `PLAN-*` 镜像行、主轮聚合行和支线行。长期任务直接指向治理文档，不另设计划壳。
5. **当前身份迁移**：

   | 旧身份 | 新身份 | 类别 | 承载 |
   | --- | --- | --- | --- |
   | `ARCH-021`、`ARCH-023`、`PLAN-009` | `REQ-199` | 核心任务 | `2026-09-22-v1-parsing-knowledge-optimization.md` |
   | `ARCH-044`、`ARCH-045`、`PLAN-039` | `REQ-200` | 核心任务 | `2026-11-27-math-parser-rendering-exploration.md` |
   | `PLAN-040` | `REQ-201` | 普通任务 | `2026-11-27-bugfix-ledger.md` |
   | `PLAN-035` | `REQ-164`（稳定 ID，不改号） | 普通任务 | `2026-11-12-toc-shape-postpass-and-rejudge.md` |
   | `ARCH-010` | `REQ-202` | 长期任务 | `standards/doc-governance.md` |
   | `ARCH-043` | `REQ-203` | 长期任务 | `trackers/roadmap.md` |
   | `ARCH-012` | `REQ-204` | 长期任务 | `trackers/roadmap.md` |

6. **只迁移活跃身份**：`completed.md`、`history/`、归档计划与历史 ADR 正文中的旧编号保持原样，不批量改写历史证据。活跃计划可保留历史文件名，但其标题、元数据、当前目标与关闭条件必须表达新身份；`PLAN-035` 仅作为 `REQ-164` 的历史别名出现。
7. **既有台账契约继续有效**：七列表头、三列语义、成功标准冻结、行内禁日期、进度措辞禁词、唯一承载指针和关闭迁移规则不变；普通任务轮同时 `In Progress` 不超过五枚，核心与长期任务不占槽。

## 后果

- 活跃编号与 QED-Engine 一致，读者不再需要区分 `ARCH`、`PLAN` 与 `REQ` 三种活跃身份。
- 每个主轮只保留一枚核心任务行，计划正文、台账状态与成功标准一一对应，减少重复登记漂移。
- 阅读顺序先看当前推进，再看普通执行切片，最后看持续方向，与项目状态快照的当前主线一致。
- 旧编号仍可用于追溯历史决定与完成证据，但不得再次作为活跃任务登记。
- 本次只调整治理与文档身份，不改变解析、知识梳理、数据库或模型调用行为。

## 取代

- 部分取代：[ADR 0006](0006-ledger-plan-carrier-contract.md) 中活跃 `PLAN-*` 镜像、主线聚合与支线承载的旧形态；台账七列、进度单源、成功标准成文、DEFECT 前缀退役等规则继续有效。
- 部分改判：[ADR 0011](0011-ledger-one-row-per-task.md) 关于活跃计划镜像行与共享计划支线行的旧口径；跨项目请求仍只登记一行，但直接使用稳定 `REQ` 承载。
- 补充：[ADR 0013](0013-ledger-row-three-elements.md) 的三列语义与 [ADR 0018](0018-task-column-bound-and-progress-ban.md) 的列界禁词；两者不因编号与顺序调整而改变。
- 取代：无。被取代：无。
