# 设计索引

状态：Current
最后更新：2026-11-27

本目录保存当前流程、接口、数据模型与验收契约（v2 纪元）。元数据规则见
[文档治理规范](../standards/doc-governance.md)；历史设计一律在 `docs/history/`（v1 在
`history/v1-20260814/design/`，使命完成的 Superseded 文档在 `history/design/`），本索引不登记它们。

本目录是**设计职责登记处**：每篇回答一个唯一问题，边界在此一次定死；后续 plans/ 文档归档晋升或新增
设计文档，先在此确定唯一归属，**禁止同类内容多文并存**。四篇同构于六段骨架（目标与非目标 /
边界与事实源 / 核心设计 / 失败与质量语义 / 验收判据 / 追溯），条文编号只在篇内解析
（`PP-n` / `PM-n` / `MI-n` / `KA-n`；跨篇引用一律写成 `篇的条文号` 的链接，日期化过程一律在
[trackers/completed.md](../trackers/completed.md)）。`核心设计` 内的守则段统一名为**「确定规范」**：按主题以 H4 分组，每个主题一张表，一行 = `编号 | 守则（结论 ＋ 判据）| 理由／例外／边界 | 实现落点 → 守护测试`（原篇末「条文表」已并入，登记表每篇只此一处）。

**探索说明**：Milvus 向量检索与数学解析器/LaTeX 重渲染仍处于 `plans/` 探索轮，尚未形成
已确认设计，因此不登记为本目录当前设计；待用户确认后再按唯一归属晋升或并入现有设计文档。

## 当前设计

| 文档 | 唯一问题 | 设计状态 | 实现状态 | 条文 | 不管（指向事实源） |
| --- | --- | --- | --- | --- | --- |
| [PDF 解析与渲染管线](parsing-pipeline.md) | 一份 PDF 怎样变成可消费的产物，以及**什么算合格** | Accepted | Verified | `PP-1~PP-20` | 状态机与 af_* 列（→ [parsing-management](parsing-management.md)、[architecture/database-design](../architecture/database-design.md)）；端点契约（→ [architecture/api](../architecture/api-contracts.md)）；引擎配置与协议（→ [model-integration](model-integration.md)）；模块清单（→ [code-map](../architecture/code-map.md)） |
| [解析管理闭环](parsing-management.md) | 一本书从「已验证书目」到「人工校验完成」，**状态如何流转、职责落在哪一段** | Accepted | Verified | `PM-1~PM-17` | 表结构 DDL（→ [architecture/database-design](../architecture/database-design.md)）；端点参数与响应（→ [architecture/api](../architecture/api-contracts.md)）；产物生成与质量判据（→ [parsing-pipeline](parsing-pipeline.md)） |
| [模型与引擎对接](model-integration.md) | 本仓库**怎样与模型服务对话**（配置、适配器契约、失败语义） | Accepted | Verified | `MI-1~MI-15` | 模型生命周期与调参（→ 根仓库 8900）；归一化映射与坐标换算（→ [parsing-pipeline](parsing-pipeline.md)）；任务状态机（→ [parsing-management](parsing-management.md)） |
| [知识点梳理与提升](knowledge-analysis.md) | 在一册书的**已生效解析版本**之上，章／节／知识点**怎样被梳理出来、由谁写、人怎么背书、背完给谁用**；课程级多证据章总结与导读怎样端到端落共享表 | Accepted | Verified | `KA-1~KA-74` | 表结构与列语义（→ [architecture/database-design](../architecture/database-design.md)）；端点参数与响应（→ [architecture/api](../architecture/api-contracts.md)）；产物合格判据与页确认门（→ [parsing-pipeline](parsing-pipeline.md)）；任务与书目状态流转（→ [parsing-management](parsing-management.md)） |

## 术语（四篇共用，裸「块」禁用）

| 定名 | 标识 | 归属条文 |
| --- | --- | --- |
| 版面块 | block | [PP-7~PP-10](parsing-pipeline.md)（结构与归一化）、[MI-7、MI-8](model-integration.md)（引擎侧事实） |
| 解析窗口 | window | [PP-11](parsing-pipeline.md)（切分与失败域）、[MI-6](model-integration.md)（协议字段） |
| 知识块 | chunk | [PP-19](parsing-pipeline.md) |
| 知识点节点 | node（`outline`／`point` 两种行型） | [KA-5~KA-7](knowledge-analysis.md)（目录两层与未归档池）、[KA-18](knowledge-analysis.md)（锚点回指的单位） |
