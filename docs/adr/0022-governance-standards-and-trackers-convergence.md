# ADR 0022：治理标准与台账事实源收敛

状态：Accepted
最后更新：2026-11-28
关联代码：无（仅文档与文档契约测试）
关联测试：`tests/contract/test_standard_governance.py`、`tests/contract/test_tracker_governance.py`、`tests/contract/test_adr_governance.py`、`tests/contract/test_document_structure.py`、`tests/contract/test_plan_governance.py`

## 现行说明

六份标准、五份追踪文档、七列四类台账、任务与计划状态分离、长期任务各自计划及 v2 ADR 分纪元归档均为现行治理契约。正文规则以标准、开发指南和待做任务为准；REQ-202 持续承载文档体系维护，不因本轮迁移完成而关闭。

## 背景

Axiom-Flow 已有六份标准与五份 tracker，但职责边界未收敛：`task-lifecycle.md` 同时承载流程、台账 schema 与关闭规则，`local-dev.md` 混合机器事实和通用目录规则；`project-status.md` 膨胀为历史日志，`roadmap.md` 同时保存当前任务与未立项方向；21 份 v2 ADR 全部处于 Accepted，包含一次性决定、已取代规则和相互叠加的台账约束。现有契约测试进一步固化了状态页元数据与 roadmap 任务引用，不能代表目标治理结构。

## 决定

1. **标准集合固定为六份＋index**：`doc-governance.md`、`adr-governance.md`、`code-standards.md`、`storage-conventions.md`、`testing.md`、`cross-project-collaboration.md`。索引只导航，不保存规范正文。
2. **拆分任务生命周期**：A/B/C/D、计划准入与开发流程迁入 `docs/guides/development.md`；七列 todo schema、状态与承载规则迁入 `docs/trackers/todo.md`；关闭与归档规则归 `doc-governance.md`。不再保留 `docs/standards/task-lifecycle.md`。
3. **本地环境迁入 guides**：`docs/standards/local-dev.md` 迁为 `docs/guides/local-dev.md`；机器绑定事实留指南，通用临时目录、日志、数据根与备份规则归 `storage-conventions.md`。
4. **保留 AF 台账模型**：todo 固定七列 `ID / 类别 / 优先级 / 状态 / 任务 / 成功标准 / 承载`；类别固定为核心任务、普通任务、跨项目支持任务、长期任务。
5. **任务与计划状态分离**：任务状态只允许 `Open / In Progress / Blocked`；`Accepted` 只属于计划。todo 不与计划状态做等值绑定。
6. **长期任务各有计划**：REQ-202、REQ-203、REQ-204 分别指向唯一长期计划；长期任务不再直接承载 standards 或 roadmap。
7. **tracker 职责固定**：todo 管未关闭工作，completed 管关闭证据，project-status 管不超过 40 行的阶段快照，roadmap 只管未立项方向，index 只导航。
8. **completed 保留六列证据账**：不为形式统一重写 111 条关闭历史。
9. **不设本地 goals**：8902 能力目标以根仓库 `docs/goals/8902-axiom-flow.md` 为正本；向量数据库管理与 RAG 归 8900，Axiom-Flow 的检索探索只提供知识内容、关系和接入契约建议。
10. **ADR 增加 Absorbed**：决定未推翻但约束已由稳定文档完整承接时，状态改为 `Absorbed` 并归档。v2 被吸收 ADR 统一进入 `docs/history/adr/v2/`，不与 v0.x/v1 同号文件混存。
11. **v2 ADR 去向**：
    - 保留并补现行说明：0001、0004、0005、0007、0009、0010、0015、0016、0020；
    - 吸收后归档：0002、0003、0006、0008、0011、0012、0013、0014、0017、0018、0019、0021。
12. **契约测试同步反转**：精确守护六标准、五 tracker、薄状态页、无执行事实 roadmap、任务状态集合、活跃/归档 v2 ADR 与下一编号；先观察预期红灯，再迁移文档。

## 后果

- 正面：工程规则、任务事实、阶段快照、能力方向与长期决策各自单一；后续开发只需从一个入口定位事实。
- 正面：AF 保留适合自身的七列承载模型与四类任务，不为对齐 Tracker 而损失任务上下文。
- 代价：需要迁移标准、指南、计划、ADR 与契约测试，并在迁移期处理预期断链。
- 代价：长期任务从轻量治理文档承载升级为各自计划，增加三份长期计划壳；换来进度与证据的单一位置。
- 缓解：completed 历史不压缩；历史 ADR 分纪元保存；所有迁移按文档契约测试先红后绿并保留回滚锚点。

## 取代

- 本 ADR 取代 v2 纪元中由 0006、0011、0013、0018、0021 叠加形成的旧台账口径；这些 ADR 的决定未推翻，但已由 todo 规则、开发指南与文档治理完整承接，转 `Absorbed`。
- 0008、0017 的固定文档体裁规则由 `doc-governance.md` 与契约测试承接，转 `Absorbed`。
- 0012 的目录卫生规则由 `storage-conventions.md` 承接，转 `Absorbed`；0009 的数据根不变量继续保留。
- 0002、0003、0014、0019 的规则已进入当前稳定文档或现行工程实践，转 `Absorbed`。
- 未被本 ADR 归档的 v2 ADR 保持 Accepted，并按本 ADR 补充现行说明。
