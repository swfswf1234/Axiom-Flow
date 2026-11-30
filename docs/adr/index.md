# ADR 索引

状态：Current
最后更新：2026-11-28

本索引登记 v2 纪元的活跃决定与已吸收决定。`Absorbed` 表示约束已由稳定文档完整承接，不表示决定被推翻。
v0.x 与 v1 决策独立保存在历史快照中，不参与 v2 编号计算。规则见
[ADR 治理规范](../standards/adr-governance.md)。

| 编号 | 标题 | 状态 | 现行入口或承接落点 |
| --- | --- | --- | --- |
| [0001](0001-v2-exploration-direction.md) | v2 探索方向：推倒重来与后端解析定位 | Accepted | [架构总览](../architecture/overview.md) |
| [0002](../history/adr/v2/0002-pending-design-location.md) | 待评审设计的目录流转 | Absorbed | [文档治理规范](../standards/doc-governance.md) |
| [0003](../history/adr/v2/0003-standards-governance-alignment.md) | 文档治理体系对齐 | Absorbed | [标准索引](../standards/index.md) |
| [0004](0004-model-boundary-and-pipeline-ownership.md) | 解析管线归位与模型直连 | Accepted | [模型对接设计](../design/model-integration.md) |
| [0005](0005-mysql-integration-test-isolation.md) | MySQL 集成测试的隔离边界 | Accepted | [测试规范](../standards/testing.md) |
| [0006](../history/adr/v2/0006-ledger-plan-carrier-contract.md) | 任务台账与计划承载契约 | Absorbed | [待做任务规则](../trackers/todo.md) |
| [0007](0007-parse-status-semantics.md) | 解析状态语义与启动期归一 | Accepted | [解析管线设计](../design/parsing-pipeline.md) |
| [0008](../history/adr/v2/0008-fixed-doc-form-and-metadata-genres.md) | 固定文档体裁与元数据 | Absorbed | [文档治理规范](../standards/doc-governance.md) |
| [0009](0009-data-root-must-be-explicit.md) | 数据根必须显式配置 | Accepted | [存储规范](../standards/storage-conventions.md) |
| [0010](0010-page-regions-are-parse-inputs.md) | 页框图是页级解析输入 | Accepted | [API 契约](../architecture/api-contracts.md) |
| [0011](../history/adr/v2/0011-ledger-one-row-per-task.md) | 台账一任务一行 | Absorbed | [待做任务规则](../trackers/todo.md) |
| [0012](../history/adr/v2/0012-workspace-directory-hygiene.md) | 工作区目录卫生 | Absorbed | [存储规范](../standards/storage-conventions.md) |
| [0013](../history/adr/v2/0013-ledger-row-three-elements.md) | 台账行的三要素 | Absorbed | [待做任务规则](../trackers/todo.md) |
| [0014](../history/adr/v2/0014-develop-branch-rename.md) | 开发分支改名 `develop` | Absorbed | [开发指南](../guides/development.md) |
| [0015](0015-db-single-source-for-readiness.md) | DB 管状态、文件系统做完整性核验 | Accepted | [解析管理设计](../design/parsing-management.md) |
| [0016](0016-af-family-rebuild-into-four-tables.md) | `af_*` 表族整族重建为四表 | Accepted | [数据库设计](../architecture/database-design.md) |
| [0017](../history/adr/v2/0017-database-design-eight-chapter-skeleton.md) | 数据库设计八章体 | Absorbed | [数据库设计](../architecture/database-design.md) |
| [0018](../history/adr/v2/0018-task-column-bound-and-progress-ban.md) | 台账任务列列界与进度禁词 | Absorbed | [待做任务规则](../trackers/todo.md) |
| [0019](../history/adr/v2/0019-curation-outcome-and-book-kind-columns.md) | 梳理结局位与种类位 | Absorbed | [数据库设计](../architecture/database-design.md) |
| [0020](0020-shared-table-write-and-llm-accounting-boundary.md) | 共享表业务写入与调用记账边界 | Accepted | [模型对接设计](../design/model-integration.md) |
| [0021](../history/adr/v2/0021-active-task-id-and-section-order.md) | 活跃任务编号、分区顺序与直接承载 | Absorbed | [待做任务规则](../trackers/todo.md) |
| [0022](0022-governance-standards-and-trackers-convergence.md) | 治理标准与台账事实源收敛 | Accepted | [文档治理规范](../standards/doc-governance.md) |

下一个可用编号：0023
