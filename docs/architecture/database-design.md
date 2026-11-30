# 数据库实现与迁移说明

设计状态：Accepted
关联文档：[根数据库设计](../../../docs/architecture/database-design.md)、[API 契约](api-contracts.md)、[代码映射](code-map.md)、[解析管理](../design/parsing-management.md)、[知识分析](../design/knowledge-analysis.md)、[文档治理规范](../standards/doc-governance.md)

> 全库列级设计正本在根文档；本篇是 `af_*` 四表的 ORM／迁移实现镜像，不另立运行语义。
> 状态流转、版本可见性、写者分域、人工确认、保留与清除的操作判据见关联设计，不在本篇复述。

## 一、前言

本篇承载 Axiom-Flow 自有 `af_*` 表族的建表与迁移事实。四张表位于共享 `qed` 数据库，表族、列形状、
索引与迁移动作由本仓库负责；共享 `qed_*` 与对端 `qt_*` 的跨库设计不复制到本篇。

| 主题 | 正本或入口 | 本篇位置 |
| --- | --- | --- |
| 全库列级设计 | `../../../docs/architecture/database-design.md` | 只保留根指针 |
| 运行语义与操作判据 | [parsing-management.md](../design/parsing-management.md)、[knowledge-analysis.md](../design/knowledge-analysis.md) | 只链接，不复述 |
| 8902 端点契约 | [api-contracts.md](api-contracts.md) | 只引用，不复制端点正文 |
| `af_*` 执行形状 | `models.py` 与 Alembic 迁移 | 第五章列清单与关键 DDL 的实现镜像 |
| 模块、测试与设计映射 | [code-map.md](code-map.md) | 第八章守护面 |

**实现镜像**的含义是：列清单用于人工审阅与守护对账，可执行结构以同版本 ORM 和迁移为准；镜像落后于
执行真源时先修迁移、ORM 与镜像，再发布。本篇不把镜像当作另一套可独立修改的设计输入。

## 二、遵循的规则

1. **前缀即所有权**：本仓只维护 `af_books`、`af_operations`、`af_pages`、`af_kp`；共享表按根契约消费。
2. **无跨族物理外键**：四表按业务键逻辑关联，不创建跨项目外键。
3. **服务不自动迁移**：启动路径没有 `create_all` 或 `upgrade`；schema 变更由独立迁移 revision 交付。
4. **ORM 与迁移同窗口**：新增列、索引或表时，ORM、迁移、列清单和测试同批交付。
5. **追加式迁移**：base 不可改写；后续结构变更只追加新 revision，不重排链序。
6. **凭据隔离**：数据库密码等只从环境读取，不进入响应、日志、异常或自由文本列。

## 三、本项目表总览

表族由 `AF_TABLES` 登记，共四张：

| 表 | 一行含义 | 版本作用域 | 结构文件 |
| --- | --- | --- | --- |
| `af_books` | 一册已同步书及其进度、结局与生效指针 | 书级 | `af_books` 列清单 |
| `af_operations` | 一次事件或一条人工意图 | parse 行即版本；intent 按类型定作用域 | `af_operations` 列清单 |
| `af_pages` | 一册书的一页在一个版本内的状态 | `(book_id, job_id, page_no)` | `af_pages` 列清单 |
| `af_kp` | 章、节或知识点节点 | 书级；`job_id` 只作取证 | `af_kp` 列清单 |

四表各有一个 `meta` JSON 扩展槽。扩展键不得进入 WHERE、函数索引或唯一键；定档后升实体列并清空对应键。

## 四、整体架构（本项目所需部分）

### 迁移链与 schema 快照

迁移链由以下线性 revision 组成：

| revision | down_revision | upgrade | 作用 |
| --- | --- | --- | --- |
| `20261022_0001` | `None` | 一次创建 `af_books`、`af_operations`、`af_pages`、`af_kp` | 唯一 base |
| `20261106_0001` | `20261022_0001` | 给 `af_books` 增加 `doc_kind`、`last_curation_result` | 链末 schema 快照 |

- `20261022_0001` 是唯一 base，一次建四表；base 的 `af_books` 不含 `doc_kind` 与 `last_curation_result`。
- `20261106_0001` 只给 `af_books` 增加这两列；base 单独不能生成链末 `af_books` schema。
- 新增列使用默认值，不回填业务数据：`doc_kind=''` 表示未声明，`last_curation_result=''` 表示从未梳理。
- 服务启动不执行迁移；schema 变更必须由独立迁移 revision 交付。

链末 revision 的两列 DDL 实现镜像（MySQL 口径）为：

```sql
ALTER TABLE af_books ADD COLUMN doc_kind VARCHAR(16) NOT NULL DEFAULT '';
ALTER TABLE af_books ADD COLUMN last_curation_result VARCHAR(16) NOT NULL DEFAULT '';
```

### 关系与版本坐标

```mermaid
erDiagram
    af_books ||--o{ af_operations : "book_id：事件与意图"
    af_books ||--o{ af_pages : "book_id + job_id：版本页"
    af_operations ||--o{ af_pages : "parse op_id = job_id"
    af_books ||--o{ af_kp : "book_id：梳理作用域"
    af_kp ||--o{ af_kp : "parent_id：自引用层级"
```

- parse 行 `op_kind='parse'`、`lifecycle='event'`、`op_id == job_id`；它同时是解析版本身份。
- `af_books.active_job_id` 指向 parse 行 `op_id`；`NULL` 表示根视图 `legacy`。
- 页行按 `(book_id, job_id, page_no)` 隔离；产物对应 `versions/<job_id>/`。
- 块编辑意图绑定版本；结构意图 `job_id=''`，跨版本存活；`af_kp.job_id` 只记取证版本，不参与作用域。
- 无物理外键；跨表一致性由仓储事务与服务端不变式维护。

## 五、详细设计

本章保留四张列清单作为 ORM 与迁移的**实现镜像**。每列一行；类型、可空、主键、VARCHAR 长度、唯一键和
索引名必须与 `models.py` 双向对账。完整可执行 DDL 以 Alembic 迁移为准，本篇不另行发明结构。

### af_books 列清单

| 列 | 类型 | 可空 | 键 | 语义 |
| --- | --- | --- | --- | --- |
| `book_id` | VARCHAR(100) | 否 | PK | 同源 `qt_books.book_id`，同步幂等键 |
| `domain_id` | VARCHAR(32) | 否 | — | 领域归属；空串 = 未归属 |
| `course_id` | VARCHAR(64) | 否 | i | 课程归属；空串 = 未归属 |
| `course_name` | VARCHAR(200) | 否 | — | 课程名 |
| `knowledge_id` | VARCHAR(100) | 否 | — | 上游知识标识 |
| `title` | VARCHAR(500) | 否 | — | 书名 |
| `part` | VARCHAR(32) | 否 | — | 分册标识 |
| `display_title` | VARCHAR(500) | 否 | — | 展示用标题 |
| `authors` | JSON | 否 | — | `list[{name, role}]` |
| `file_path` | VARCHAR(512) | 否 | — | 源 PDF 的数据根相对路径 |
| `doc_kind` | VARCHAR(16) | 否 | — | `textbook`/`exercise` 两值闭集，由同步行 `roles` 派生；`''` = 未声明 |
| `page_count` | INT | 是 | — | 全书页数；`NULL` = 尚未 ingest |
| `sha256` | VARCHAR(64) | 否 | — | 源 PDF SHA-256 |
| `ingest_status` | VARCHAR(16) | 否 | — | `none`/`ingesting`/`ingested`/`failed` |
| `ingested_at` | DATETIME | 是 | — | ingest 完成时刻（UTC naive）；`NULL` = 从未 ingest |
| `parse_status` | VARCHAR(24) | 否 | i | 只表达进度：`pending`/`parsing` |
| `last_parse_result` | VARCHAR(16) | 否 | — | `completed`/`partial`/`failed`/`interrupted`；`''` = 从未有任务 |
| `last_curation_result` | VARCHAR(16) | 否 | — | `completed`/`partial`/`failed`/`interrupted`；`''` = 从未梳理 |
| `pages_done` | INT | 否 | — | 生效版本已 `parsed` 页数 |
| `active_job_id` | VARCHAR(64) | 是 | — | 生效解析版本 = `af_operations.op_id`；`NULL` = 根视图 `legacy` |
| `notes` | TEXT | 是 | — | 人工备注 |
| `meta` | JSON | 是 | — | 结构化扩展槽；同步 upsert 不得触碰 |
| `synced_at` | DATETIME | 否 | — | 最近一次同步时刻 |
| `updated_at` | DATETIME | 否 | — | 最近一次本侧写入时刻 |

索引：`ix_af_books_course(course_id)`、`ix_af_books_status(parse_status)`。

### af_operations 列清单

| 列 | 类型 | 可空 | 键 | 语义 |
| --- | --- | --- | --- | --- |
| `op_id` | VARCHAR(64) | 否 | PK | 事件身份；parse 行的 `op_id` 就是版本号 |
| `book_id` | VARCHAR(100) | 否 | i | 书级作用域 |
| `job_id` | VARCHAR(64) | 否 `''` | i | parse 行等于 `op_id`；edit 绑版本；kp 记取证版本；structure/ingest/sync/purge 为空串 |
| `op_kind` | VARCHAR(24) | 否 | i | `parse`/`edit`/`structure`/`confirm`/`ingest`/`sync`/`purge`/`index`/`kp`；扩值须评审 |
| `lifecycle` | VARCHAR(16) | 否 `event` | — | `event` = 流水；`intent` = 人工当前态 |
| `actor` | VARCHAR(16) | 否 `human` | — | `human`/`system`/`model` |
| `page_no` | INTEGER | 是 | i | 页坐标；`NULL` = 不落在具体页 |
| `block_index` | INTEGER | 是 | i | 版本内块坐标；edit 使用 |
| `target_id` | VARCHAR(64) | 否 `''` | — | structure = `region_id`；kp = `gen_batch`；其余通常为空串 |
| `intent_key` | VARCHAR(64) | 是 | UQ | 意图幂等键；`event` 行恒 `NULL` |
| `engine` | VARCHAR(24) | 否 `''` | — | parse 行显式引擎名；空串不是回落值 |
| `pages` | JSON | 是 | — | parse 请求页集；`NULL` = 全本 |
| `page_count` | INTEGER | 是 | — | 受理时的全书页数快照 |
| `source_sha256` | VARCHAR(64) | 否 `''` | — | 本版实际使用的源文件 SHA-256 |
| `parser_signature` | VARCHAR(64) | 否 `''` | i | 解析代际签名；空串 = 未知，只判需重跑 |
| `embedding_signature` | VARCHAR(64) | 否 `''` | — | 检索索引代际签名；未分配写者，非空值禁止 |
| `render_profile` | VARCHAR(32) | 否 `''` | — | 版本级产物格式档案 |
| `status` | VARCHAR(16) | 否 `queued` | i | parse 六态；非 parse 只用 `ok`/`failed` |
| `progress` | JSON | 否 `{}` | — | parse 进度读数；内部时刻键在对外序列化时剥离 |
| `failed_pages` | JSON | 否 `[]` | — | 结构化失败页码数组，不截断 |
| `error` | VARCHAR(500) | 否 `''` | — | 人读错误摘要 |
| `payload` | JSON | 否 `{}` | — | 操作载荷；形状闭集，禁自由键 |
| `result` | JSON | 是 | — | 结果明细；`NULL` = 无额外读数 |
| `note` | VARCHAR(1000) | 否 `''` | — | 人写备注 |
| `meta` | JSON | 是 | — | 结构化扩展槽 |
| `created_at` | DATETIME | 否 | — | 事件发生时刻（UTC naive） |
| `updated_at` | DATETIME | 否 | — | parse 事件的条件回写会移动本列；非 parse event 恒等于 `created_at` |

键与索引：`uq_af_operations_intent(intent_key)`、`ix_af_operations_book(book_id, op_kind, created_at)`、
`ix_af_operations_version(job_id, page_no)`、`ix_af_operations_sig(book_id, parser_signature, status)`。
`embedding_signature` 不建索引；新增索引必须随独立 schema revision 交付。

### af_pages 列清单

| 列 | 类型 | 可空 | 键 | 语义 |
| --- | --- | --- | --- | --- |
| `book_id` | VARCHAR(100) | 否 | PK | 书级作用域 |
| `job_id` | VARCHAR(64) | 否 | PK | 解析版本；`legacy` = 根视图存量 |
| `page_no` | INT | 否 | PK | 1 基页码 |
| `status` | VARCHAR(16) | 否 | — | `pending` 为 DDL 默认；运行写 `parsed`/`failed` |
| `source` | VARCHAR(24) | 否 | — | 实际引擎标识 |
| `quality` | JSON | 是 | — | 页级质量信号 |
| `error` | VARCHAR(500) | 否 | — | 该页失败原因 |
| `artifacts` | JSON | 是 | — | 在位产物索引；不存正文或绝对路径，不作就绪判据 |
| `confirm_state` | VARCHAR(16) | 否 `unconfirmed` | — | 版本内人工确认态 |
| `section_kind` | VARCHAR(16) | 否 `''` | — | 页域角色闭集；空串 = 未判 |
| `meta` | JSON | 是 | — | 结构化扩展槽 |
| `parsed_at` | DATETIME | 是 | — | 产物落盘并提交页行的时刻 |

### af_kp 列清单

| 列 | 类型 | 可空 | 键 | 语义 |
| --- | --- | --- | --- | --- |
| `node_id` | VARCHAR(64) | 否 | PK | 稳定身份 `afkp-<hex12>`，服务端随机发放 |
| `book_id` | VARCHAR(100) | 否 | i | 梳理作用域 = 一册书 |
| `job_id` | VARCHAR(64) | 否 `''` | — | 取证版本；空串 = 人工直填或根视图；只作溯源 |
| `node_kind` | VARCHAR(16) | 否 `point` | i | `outline`/`point` |
| `parent_id` | VARCHAR(64) | 是 | i | 自引用父节点；`NULL` 的 point = 未归档池 |
| `depth` | INTEGER | 是 | — | outline 层级 1=章、2=节；point 为 `NULL` |
| `order_hint` | INTEGER | 是 | — | 目录前序或学习顺序提示 |
| `name` | VARCHAR(500) | 否 | — | 展示名 |
| `norm_key` | VARCHAR(200) | 否 | i | 去重键；同父唯一由服务端校验 |
| `role` | VARCHAR(16) | 否 `''` | — | `''`/`core`/`explainer`/`example` |
| `type` | VARCHAR(16) | 否 `''` | — | point 的 `memory`/`procedure`/`concept`/`design`；outline 为空串 |
| `summary` | VARCHAR(1000) | 否 `''` | — | 一句话总结；长叙述不落此列 |
| `links` | JSON | 是 | — | `[{kind,to,note}]` 关系简单写 |
| `anchors` | JSON | 是 | — | PDF 页序与块级来源锚点 |
| `narrative_ref` | VARCHAR(200) | 否 `''` | — | `kp/` 下长文单段文件名；空串 = 无 |
| `gen_status` | VARCHAR(16) | 否 `candidate` | i | `draft`/`candidate`/`rejected`；只有机器写 |
| `confirmed` | INTEGER | 否 0 | — | 人工确认位 0/1；只有人工可置 1 |
| `gen_batch` | VARCHAR(64) | 否 `''` | i | 梳理批次分组键 |
| `model_ref` | VARCHAR(128) | 否 `''` | — | 产出者标识 |
| `rev` | INTEGER | 否 0 | — | 乐观并发序号 |
| `meta` | JSON | 是 | — | 结构化扩展槽 |
| `created_at` | DATETIME | 否 | — | 节点建行时刻 |
| `updated_at` | DATETIME | 否 | — | 最近改写时刻 |

键与索引：`ix_af_kp_book(book_id, node_kind, gen_status)`、`ix_af_kp_parent(parent_id)`、
`ix_af_kp_batch(gen_batch)`、`ix_af_kp_norm(book_id, node_kind, norm_key)`。

## 六、与 QED-Engine 的交互与同步契约

共享表结构与读写边界以根仓库契约为正本；本仓只登记实际消费面，不复制对端结构。

| 表 | 本仓使用边界 | 结构正本 |
| --- | --- | --- |
| `qed_domain` | 领域坐标；只读 | 根数据库设计 |
| `qed_course` | 课程坐标；只读 | 根数据库设计 |
| `qed_knowledge_point` | 读取知识坐标；课程级 outline 按显式 `chapter_kp_id` 更新 | 根数据库设计 |
| `qed_llm_calls` | 统一调用账；生产账由 8900 追加写 | 根数据库设计 |

跨仓接口见 `../../../docs/architecture/api-contracts.md`；全库表设计见
`../../../docs/architecture/database-design.md`。跨服务语义变化同时更新接口契约并通知消费方。

## 七、变更与运维

### 迁移不变量

- **服务不自动迁移**：启动只做状态归一，不执行 `create_all`/`upgrade`。
- **线性追加**：新 revision 只追加；base 不可改写，链序不可重排。
- **降级有损**：base downgrade 会删除四表；`20261106_0001` downgrade 会删除 `doc_kind` 与
  `last_curation_result`。
- **DB 与文件解耦**：迁移不删除数据根产物，也不反向灌页行或改写产物正文。
- **同步交付**：列、索引或表变更必须同步 ORM、迁移 revision、实现镜像与契约测试。

### 凭据与变更面

凭据只从环境或 `.env` 读取，不下发、不落日志、不进入异常。表或列变更的完整改动面包括：根文档全库设计、
`AF_TABLES`、`models.py`、Alembic revision、本篇表清单与列清单、清除面白名单、`AdminPurgeCounts` 字段、
集成夹具 DROP 白名单和对应测试。保留与清除的操作判据见关联设计，不在结构镜像中另立策略。

## 八、守护与验证

### 守护不变量

- 固定文档契约要求本篇保持八章 H2、规定头元数据与四张 `### <table> 列清单`。
- 列清单与 `models.py`、迁移 revision 双向对账列名、类型、可空、主键、VARCHAR 长度、唯一键与索引名；一列必须一行。
- 正文契约段不写过程编号与绝对日期。
- 表族治理要求 `af_` 新表必须登记 `AF_TABLES`，清除模型与 DROP 白名单由表族派生。
- 迁移必须在 SQLite 与显式隔离的 MySQL 测试库验证升降级、四表建齐、主键/唯一键形状、默认值与 `legacy` 哨兵。
- 同步幂等、`meta` 保护区、意图 upsert、版本作用域、结构意图幂等替换、人工确认门与清除面的库内同构
  必须由对应行为契约持续守护。
