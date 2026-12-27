# 代码映射

设计状态：Accepted
关联文档：[API 契约](api-contracts.md)、[数据库设计](database-design.md)、[系统概览](overview.md)、[解析管线](../design/parsing-pipeline.md)、[解析管理](../design/parsing-management.md)、[模型集成](../design/model-integration.md)、[知识分析](../design/knowledge-analysis.md)、[代码规范](../standards/code-standards.md)

## 目的与边界

映射范围为 `src/axiom_flow/` 全部受管包与模块、`scripts/` 与仓库级临时、日志和评估目录；
映射目标为 `docs/architecture/` 契约正文与 `docs/design/` 四篇的守则条文。

本表登记**受管模块 ↔ 设计事实源 ↔ 关联测试**的对应关系，是「改动落在哪个模块、契约写在哪儿、
由哪条测试守护」的唯一映射入口。它只回答三件事：

- 这个模块**是什么层级、担什么职责**（一句话，不含行为判据）；
- 它的**契约与判据事实源**在哪（固定文档小节，或 `design/` 的条文编号 `PP-n` / `PM-n` / `MI-n` / `KA-n`）；
- 它的**回归面**是哪几条测试。

`src/axiom_flow/` 下的 `application/`、`domain/`、`infrastructure/`、`tools/`、`worker/` 不属于受管模块集合；
受管范围以本表模块行为准。

**本表不复述行为判据**：同一事实只在 `design/` 条文表或 `architecture/` 契约小节出现一次，本表以编号
反向指过去。模块职责或契约变化时，同一变更内同步本表与对应设计文档。

### 本篇不管

| 不在本表范围 | 事实源位置 |
| --- | --- |
| 端点契约、请求/响应字段、错误码 | [api.md](api-contracts.md) |
| 表结构、列语义、迁移序列 | [database-design.md](database-design.md) |
| 解析管线条文（预处理/引擎/归一化/落盘/分块） | `docs/design/parsing-pipeline.md`（PP-1~PP-23） |
| 书目与版本管理条文 | `docs/design/parsing-management.md`（PM-1~PM-17） |
| 模型服务对接与配置条文 | `docs/design/model-integration.md`（MI-1~MI-15） |
| 知识点梳理与提升条文（发起、批次三态、写者分域、确认与提升通路） | `docs/design/knowledge-analysis.md`（KA-1~KA-74） |
| 测试分层与门禁命令 | [testing.md](../standards/testing.md)、[development.md](../guides/development.md) |

## 当前契约

### 受管模块

「层级」列说明调用链位置；「事实源」列给出该模块行为判据的**权威出处**（条文编号或固定文档小节）；
「关联测试」是该模块的回归面。路径列逐字与仓库目录/文件一致（守护按模块路径存在性对账）。

| 路径 | 层级 | 一句话职责 | 事实源（条文 / 固定文档小节） | 关联测试 |
| --- | --- | --- | --- | --- |
| `src/axiom_flow/api/` | 接口层 | 对外 `/api/v1` 路由，只做协议适配与读取作用域解析 | [api.md](api-contracts.md) 全文；`_read_scope` 唯一入口见 api.md「兼容与不可变规则」；PM-6、PM-10、PM-16、PP-23 | `tests/contract/test_api_v1_contract.py` |
| `src/axiom_flow/api/main.py` | 接口层 | 公共契约端点（含 ③ 同书批量页读取 `POST …/pages/batch`（共用 `_read_scope` 与单页投影）与只读重跑建议 `GET …/reparse-plan`、`POST …/parse-jobs` 的 `scope + pages` 受理复位；④ 梳理与复核十二条（含课程级章总结与导读生成一条），长文两条腿成对开在节点路径上、章导读生成一条、总结重生成一条；进度面的在飞两条腿＝`draft` 行 ∧ 在途登记，404 判据＝行／流水／登记三者全无）+ lifespan 启动期归一与瞬态残留告警 + 梳理槽位与调用身份的装配点（接线不全当场 503、零写入）+ 确认即同步课后练习的出站回调（置位成功后 POST 8900 同步腿；先提交再回调、失败只记警告） | [api.md](api-contracts.md)「① 生命周期与健康」「② 数据查询」「③ 解析结果与 PDF 对照」「④ 梳理与复核通路」；PM-12；PP-4、PP-23；KA-22、KA-24、KA-30、KA-40、KA-42、KA-44、KA-45、KA-47、KA-48、KA-57、KA-74 | `tests/contract/test_api_v1_contract.py`、`tests/contract/test_chapter_text_api_contract.py`、`tests/unit/test_orchestrator.py`、`tests/contract/test_reparse_scope.py` |
| `src/axiom_flow/api/admin.py` | 运维接口层 | 非公开管理面：`af_*` 表族行 + `parsed/` 产物一键清除 | [api-contracts.md](api-contracts.md)「非公开管理面」节（挂载/token/双确认/守卫次序/六条不变式）；[parsing-management.md](../design/parsing-management.md) PM-17；PP-4 | `tests/contract/test_api_v1_contract.py`（`TestAdminPurgeEndpoint`） |
| `src/axiom_flow/ingest/` | 预处理 | PDF 导入、页图渲染（根视图唯一产物 `pages/`）、原子落盘与 `versions/<job_id>/` 版本目录播种 | PP-2、PP-3、PP-4、PP-5、PP-15、PP-16；[api.md](api-contracts.md) ingest 端点节 | `tests/unit/test_ingest.py`、`tests/contract/test_storage_conventions_governance.py` |
| `src/axiom_flow/orchestrator/` | 编排层 | 解析侧＝全本按窗口串行提交、逐页解析、区域驱动逐框提交、失败语义、分块重建、af_* 回写、版本激活；梳理侧＝受理门、两阶段执行体、收尾与启动期归一、长文与删除通路 | PP-11、PP-13、PP-14、PP-16、PP-17、PP-18、PP-21；PM-8、PM-11、PM-12、PM-15；MI-12 | `tests/unit/test_orchestrator.py`、`tests/integration/test_parse_persistence.py`、`tests/smoke/test_live_mineru_chain.py` |
| `src/axiom_flow/orchestrator/jobs.py` | 编排层 | 后台单 worker 队列与任务生命周期转发；梳理批次的唯一引擎入口 （在此过一次记账包装器）与接线不全的受理期拒跑、受理到首枚目录行落库之间的在途登记（唯一读者是进度面，不参与受理门、不落盘） | [parsing-pipeline.md](../design/parsing-pipeline.md) PM-8；[api.md](api-contracts.md)「单占用与排队」；[knowledge-analysis.md](../design/knowledge-analysis.md) KA-22、KA-23、KA-27、KA-40 | `tests/unit/test_orchestrator.py`、`tests/unit/test_knowledge_pipeline.py` |
| `src/axiom_flow/orchestrator/pipeline.py` | 编排层 | 一次解析版本的执行主体（窗口循环、区域驱动逐框裁剪与一框至多一块、页级持久化、终态判定、激活轮换删旧版本、版本 book.json 生成；根 manifest 排除 `versions/`） | [parsing-pipeline.md](../design/parsing-pipeline.md) PP-11、PP-13、PP-14、PP-18、PP-21；[解析状态语义](../adr/0007-parse-status-semantics.md)；PM-11、PM-15；MI-9 | `tests/unit/test_orchestrator.py`、`tests/integration/test_parse_persistence.py` |
| `src/axiom_flow/orchestrator/signature.py` | 编排层 | 解析代际签名的 canonical 计算与重跑判定纯函数（不探模型服务，版本读数由受理面注入；仅作建议信号，不进受理门） | [database-design.md](database-design.md)「`af_operations` 列清单」的 `parser_signature` 行；[数据库就绪与产物回落边界](../adr/0015-db-single-source-for-readiness.md) | `tests/unit/test_parser_signature.py` |
| `src/axiom_flow/orchestrator/reparse.py` | 编排层 | 重跑范围解析与只读建议：`scope + pages` 解析成目标页、逐页 DB 状态 + 文件核验给出建议与理由（只建议不替人决定） | [数据库就绪与产物回落边界](../adr/0015-db-single-source-for-readiness.md)；[api.md](api-contracts.md)「`GET …/reparse-plan`」「`POST …/parse-jobs`」 | `tests/contract/test_reparse_scope.py`、`tests/unit/test_reparse_artifacts.py` |
| `src/axiom_flow/reference.py` | 适配层 | 章级检索包：章标题与子点清单确定性取词（≤8）、中文维基→英文维基→数学专业源三级回退、摘要首段清洗与限长去重、进程内缓存、异常 fail-open；只读网络、不写库不落盘、零模型调用，只服务章腿材料第四块 | [knowledge-analysis.md](../design/knowledge-analysis.md) `KA-72`；[模型边界与管线归属](../adr/0004-model-boundary-and-pipeline-ownership.md) | `tests/unit/test_reference.py` |
| `src/axiom_flow/orchestrator/knowledge.py` | 编排层 | 梳理批次的阶段化执行体（受理门与取证集、`stage` 分流、目录判页与条目腿、印刷页码偏移直查与容错回定位、家具剔除、失败域与收尾归一、长文与删除、章导读生成；`content` 只更新在册目录行总结与取材区间、不建点行；教材内部习题按行首题号闭集成行；配套习题从目标教材取题面、从习题集本册取解答，题行／题包只落习题集章下，目标教材零写入；按失败节点重跑、选中题重解析与读面投影、记账包装器） | [knowledge-analysis.md](../design/knowledge-analysis.md) `KA-1~KA-3、KA-5~KA-23、KA-25~KA-27、KA-29~KA-74`；[database-design.md](database-design.md)「`af_kp` 列清单」 | `tests/unit/test_knowledge_pipeline.py`、`tests/unit/test_chapter_text.py`、`tests/contract/test_api_v1_contract.py` |
| `src/axiom_flow/engines/` | 适配层 | 引擎适配器（MinerU）与显式分派工厂；文本梳理协议 `KnowledgeEngine` 与文本槽位登记面（登记一枚 `qed-gateway`＝经 8900 网关的适配器，prompt 在本仓组装、回复的非法 JSON 转义在此补计；目录三条腿 `toc_pages`／`toc_entries`／`toc_verify` 的提示词同样在本仓组装（判页回页号集与附件页集、整理走三段竖线行而不是 JSON（层级段收 1／2／3 与明写章标签，其余坏层级丢弃）、核对每条一形），域外页号在适配器里整条弃用；题腿 `exercise`（题界由规则给、模型只确认解答起始行、题面与解答由程序按原文切片）；点腿除总结外产出「要掌握什么」与关键定义两枚详情读数（`KA-57`）；空槽位名与闭集外名字一律 503、不回落） | MI-2、MI-3、MI-4、MI-5、MI-6、MI-7、MI-8、MI-10、MI-11、MI-12、MI-13、MI-16、PP-12、KA-22、KA-31、KA-32、KA-35、KA-37、KA-38、KA-43、KA-45、KA-48、KA-56、KA-57、KA-72、KA-73、KA-74 | `tests/unit/test_engines.py`、`tests/unit/test_engine_factory.py`、`tests/unit/test_engine_kp_gateway.py`、`tests/smoke/test_live_mineru_chain.py` |
| `src/axiom_flow/normalize/` | 后处理 | 统一 blocks 归一化、坐标换算、可见丢弃、公式定界符剥离、知识块切分与质量信号；`intents.py`＝人工类型改判的读时回放（只覆盖判别维，零写回）；`furniture.py`＝跨页重复线的页域判据（读时派生、零写库）与梳理取材的剔除面（逐页家具文本 ∪ 整行删副本，产物不动）；`toc.py`＝书自身目录页的条目腿（行末引导点与印刷页码剔离、折行拼回、偏移众数标定与窗口内回定位、容错趟的正文候选行索引＝`BodyNameIndex`（`_fold_math` 折叠同串与近似两把）＋窗口内取最早一枚＝`pick_in_window`、行内第二条目再拆与页级命中率复核；判页样本的取材封顶＝`page_sample_text` 按预算逐块截字，回落腿的非知识点身份位集合＝`reference_role_for_name`；教材内部习题的题号闭集与同父单调序＝`exercise_item_entries`（`【N】`／`(N)`／`1-3`／`1.`／`1、`，点号后带 `(?!\d)`）；`exercise.py`＝习题集侧按页切题（题号闭集＋单调序，切出每题正文与页区间）） | PP-7、PP-8、PP-9、PP-10、PP-19、PP-20；MI-8；PM-5、PM-19；KA-29、KA-33、KA-35、KA-36、KA-37、KA-38、KA-39、KA-41、KA-44、KA-49、KA-50、KA-53 | `tests/unit/test_normalize.py`、`tests/unit/test_chunking.py`、`tests/contract/test_api_v1_contract.py`（回放面）、`tests/unit/test_knowledge_pipeline.py`（取证面、剔除面与条目腿并进） |
| `src/axiom_flow/db/` | 持久层 | `af_*` 四表 ORM 与仓储（`BookRepository`/`OperationRepository`/`PageRepository`/`KpRepository`：事件与意图两态、`intent_key` 幂等 upsert、结构意图全量声明、版本作用域读写、进度/结局分列、`af_kp` 条件更新冲突回读最新 `rev`、清除原语） | [database-design.md](database-design.md) 列清单与条文语义节；[af_* 四表重建与命名空间](../adr/0016-af-family-rebuild-into-four-tables.md)；[api.md](api-contracts.md)「PUT …/structure」小节；PM-1、PM-2、PM-3、PM-4、PM-5、PM-6、PM-9、PM-10、PM-17、PM-18；[knowledge-analysis.md](../design/knowledge-analysis.md)（KA-11 写者分域与长文指针一条、KA-12 乐观并发、KA-27 批次流水的正向断言与 KA-28 域外值守护、KA-30 的 `set_narrative_ref`、KA-40 的同批定稿写手 `repoint_draft_outline`、KA-52 的载荷第六键与作废面 `parent_ids` 收窄） | `tests/unit/test_db.py`、`tests/unit/test_db_knowledge.py`、`tests/unit/test_db_table_family_governance.py`、`tests/contract/test_api_v1_contract.py`、`tests/integration/test_concurrency_criteria.py` |
| `src/axiom_flow/db/llm_ledger.py` | 持久层 | 共享表 `qed_llm_calls` 的既有本地追加写器（只有一条 `INSERT`、不建 ORM、不进 `Base.metadata`；仅供显式隔离测试与兼容性验证，不是生产记账通路） | [knowledge-analysis.md](../design/knowledge-analysis.md) `KA-23`；[database-design.md](database-design.md)「共享表登记面」；[共享表写入与调用账边界](../adr/0020-shared-table-write-and-llm-accounting-boundary.md)；MI-13 | `tests/unit/test_db_llm_ledger.py`、`tests/integration/test_llm_call_ledger.py` |
| `src/axiom_flow/db/shared_knowledge.py` | 持久层 | 共享 `qed_knowledge_point` 课程级章行的最小 raw-SQL 仓储：按显式 `kp_id` 读锁与三列条件更新，不建表、不进 `Base.metadata`、不复制根侧 ORM | [knowledge-analysis.md](../design/knowledge-analysis.md) `KA-16`、`KA-74`；[database-design.md](database-design.md)「共享表登记面」；[共享表写入与调用账边界](../adr/0020-shared-table-write-and-llm-accounting-boundary.md) | `tests/unit/test_shared_chapter_text.py`、`tests/support/shared_knowledge_schema.py` |
| `src/axiom_flow/orchestrator/chapter_text.py` | 编排层 | 课程级章证据的规范化与哈希、既有章腿复用、目标预检与生成后锁内快照复核、内容寻址导读原子写及三列同事务落库；不含页块溯源、不建点 | [knowledge-analysis.md](../design/knowledge-analysis.md) `KA-16`、`KA-23`、`KA-45`、`KA-74`；[api.md](api-contracts.md)「POST /api/v1/kp/merge/chapter-text」；[共享表写入与调用账边界](../adr/0020-shared-table-write-and-llm-accounting-boundary.md) | `tests/unit/test_chapter_text.py`、`tests/unit/test_shared_chapter_text.py`、`tests/contract/test_chapter_text_api_contract.py` |
| `src/axiom_flow/db/engine.py` | 持久层 | 双 Session 工厂（业务库 / 测试库）与连接参数装配 | [database-design.md](database-design.md)「边界」；[MySQL 集成测试隔离](../adr/0005-mysql-integration-test-isolation.md) | `tests/integration/test_parse_persistence.py` |
| `src/axiom_flow/migrations/` | 持久层 | Alembic 线性迁移：唯一 base 建 `af_*` 四表，后续 revision 只追加；`downgrade` 可重复 | [database-design.md](database-design.md)「迁移链与 schema 快照」与「遵循的规则」的无自动迁移约定；[af_* 四表重建与命名空间](../adr/0016-af-family-rebuild-into-four-tables.md) | `tests/unit/test_db_migrations.py`、`tests/integration/test_parse_persistence.py` |
| `src/axiom_flow/schemas.py` | 契约模型 | 统一格式与请求/响应的 Pydantic 单一事实源 | [api.md](api-contracts.md)「兼容承诺」；PP-7、PP-20、PP-23；PM-8、PM-10；KA-31、KA-34、KA-42、KA-43、KA-44、KA-45、KA-47、KA-48、KA-51、KA-52、KA-53、KA-57、KA-74 | `tests/unit/test_schemas.py` |
| `src/axiom_flow/config.py` | 配置 | 三段式配置读取、数据根 fail-closed 解析与 `.env` 走查（含管理面 fail-closed 校验）；梳理出站三键有内置默认，按键存在取值，显式空值停用槽位，闭集外名由工厂拒绝；`.env.example` 登记三键与默认口径 | MI-1、MI-13；[model-integration.md](../design/model-integration.md)「配置键」表；PM-11 的超时/窗口键；KA-22 的槽位默认值；[api.md](api-contracts.md)「非公开管理面」；[数据根显式配置](../adr/0009-data-root-must-be-explicit.md)；[operations.md](../guides/operations.md)「数据目录」 | `tests/unit/test_config.py`、`tests/unit/test_engine_factory.py`、`tests/contract/test_api_v1_contract.py`、`tests/contract/test_storage_conventions_governance.py` |

## 失败与兼容语义

- **模块新增/移动/删除**：与代码同一变更内同步本表；先用 `rg` 全库确认旧路径无残余引用，再改
  本表与对应设计文档（治理规范「代码与文档追溯」）。
- **只映射、不裁决**：模块完成度以事实源与测试面为准；本表若与 `design/`
  条文冲突，以条文为准并修正本表。

### 路径边界

以下路径不属于受管模块集合，其稳定归属与承接关系如下：

| 路径 | 取代者 |
| --- | --- |
| `src/axiom_flow/migrations/script.py.mako` | 不属于 Python 受管模块；Alembic revision 生成模板 | [database-design.md](database-design.md)「迁移链与 schema 快照」 |
| `pyproject.toml` | 不属于 Python 受管模块；依赖与静态检查配置正本 | [code-standards.md](../standards/code-standards.md) |

## 验证与追溯

### 映射与形式守护

- **映射守护**：`tests/contract/test_architecture_documents.py` 必须断言本表覆盖关键模块路径与设计文档；
  `tests/contract/test_code_document_mapping.py` 必须断言设计文档与模块双向可达、链接无残余。
- **形式守护**：`tests/contract/test_fixed_document_form.py` 必须校验本表仅含两项头元数据、H2 保持四段骨架、正文无过程编号与日期，
  并逐条校验「关联测试」列中的测试文件真实存在。
- **维护触发**：模块新增、移动、删除或职责变化时，同一变更内同步本表、对应设计文档与关联测试。
