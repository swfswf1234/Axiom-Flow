# Axiom-Flow Agent 执行协议

## 项目目标

Axiom-Flow 是 QED-Engine 的后端解析组件（v2 探索纪元，ADR 0001）：把 PDF 教材完整解析为统一
格式（Markdown/LaTeX/结构化块），支撑 QED-Engine 前端高还原对照展示与人工校验修改。前端由
QED-Engine 负责，本仓库只保证 API 契约与产物格式稳定。

**模型生命周期归 8900、解析管线归本仓库**（ADR 0004）：模型文件/启停/探针/调参由根仓库 8900 管理，
本仓库经**引擎适配器直连模型服务**（MinerU 先落地，PaddleOCR-VL/qwen-vl 预留），不感知具体模型。
当前重点是基本解析与分块，检索/知识图谱为后续探索项。

## 快速开始

接到任务后按顺序执行：

1. 检查工作树和当前分支，保留用户已有变更；根仓库 agent 在本仓库仅做非 git 只读检查，不执行 `status`/`log`/`diff` 等任何 git 命令。
2. 先读 `docs/trackers/project-status.md`（30 秒现状）与 `docs/architecture/overview.md` 了解
   拓扑，再从 `docs/index.md` 进入对应文档域，阅读 `docs/trackers/todo.md`（任务清单）和
   关联计划。
3. 从 `docs/standards/index.md` 选择本任务适用的强制规则；开发命令查
   `docs/guides/development.md`，运行与数据操作查 `docs/guides/operations.md`。
4. 按下方「标准映射」定位本任务需要的标准与文档；在 `docs/architecture/code-map.md` 定位受影响
   模块、DesignRef、实现状态和测试。
5. 阅读对应 architecture、design 和 Accepted ADR；v0.x、v1 与已吸收 v2 资料只查
   `docs/history/`（解释背景，不覆盖当前设计）。

常用定位命令：

```powershell
rg -n "<关键词>" src tests docs
rg -n "<接口或状态名>" docs/adr docs/design docs/history
```

## 标准映射（概念 → 本仓库文件）

全局 agent 工具层与技能只引用「概念」，实际文件以本表为准。

| 概念 | 本仓库文件 |
| --- | --- |
| 项目状态快照 | [docs/trackers/project-status.md](docs/trackers/project-status.md) |
| 文档治理 | [docs/standards/doc-governance.md](docs/standards/doc-governance.md) |
| ADR 治理 | [docs/standards/adr-governance.md](docs/standards/adr-governance.md) |
| 任务分类、计划与并发 | [docs/guides/development.md](docs/guides/development.md) |
| 测试门禁 | [docs/standards/testing.md](docs/standards/testing.md) |
| 跨项目协作 | [docs/standards/cross-project-collaboration.md](docs/standards/cross-project-collaboration.md) |
| 代码规范 | [docs/standards/code-standards.md](docs/standards/code-standards.md) |
| 临时目录与数据存储 | [docs/standards/storage-conventions.md](docs/standards/storage-conventions.md) |
| 本地环境 | [docs/guides/local-dev.md](docs/guides/local-dev.md) |
| 模块映射 | [docs/architecture/code-map.md](docs/architecture/code-map.md) |
| 开发/联调门禁 | [docs/guides/development.md](docs/guides/development.md) |
| 全部入口汇总 | [docs/index.md](docs/index.md) |

## 任务路由

| 任务 | 首查实现 | 设计/协议 | 定向测试 |
| --- | --- | --- | --- |
| 解析编排、任务/页状态、质量信号 | `src/axiom_flow/orchestrator/`（待实现） | `docs/design/parsing-pipeline.md` | `tests/unit/`、`tests/integration/` |
| 引擎适配与归一化 | `src/axiom_flow/engines/`、`normalize/`（待实现） | `docs/design/model-integration.md` | `tests/unit/` |
| PDF 导入与页图 | `src/axiom_flow/ingest/` | `docs/design/parsing-pipeline.md` | `tests/unit/test_ingest.py` |
| 书目同步 / af_* 表 / 块编辑 | `src/axiom_flow/db/`（待实现） | `docs/design/parsing-management.md`、`docs/architecture/database-design.md` | `tests/unit/`、契约测试 |
| 统一格式与 schemas | `src/axiom_flow/schemas.py` | `docs/design/parsing-pipeline.md` | `tests/unit/test_schemas.py` |
| API 端点 | `src/axiom_flow/api/` | `docs/architecture/api-contracts.md` | `tests/contract/test_api_v1_contract.py` |
| 模型启停、容器 | 根仓库 `scripts/image-model/`（本仓库只读引用） | `docs/design/model-integration.md` | 经 8900 控制台冒烟 |
| 文档体系、计划、ADR | `docs/` | `docs/standards/doc-governance.md`、`adr-governance.md` | `tests/contract/` |
| 测试分层与门禁 | `tests/`、`pyproject.toml` | `docs/standards/testing.md` | `tests/contract/test_test_suite_governance.py` |

表格只提供入口；准确文件映射始终以 `docs/architecture/code-map.md` 为准。

## 问题定位

| 现象 | 首查位置 | 首个验证 |
| --- | --- | --- |
| API 503、模型服务未起 | `docs/guides/operations.md`、根仓库 `scripts/image-model/` | 经 8900 启停 MinerU 后重试 |
| 解析失败/空输出/超时 | `orchestrator/`、`engines/`、模型服务日志 | 冒烟链路测试 |
| 归一化块类型/坐标异常 | `normalize/`、`schemas.py` | 低质量页/坐标系构造验证 |
| 产物缺失或哈希不符 | `orchestrator/` 落盘逻辑、`manifest.json` | 产物完整性测试 |
| 书目同步/编辑不落库 | `db/`、`api/`、`af_*` 表 | sync 幂等 / edit upsert 测试 |
| WSL 不可达 | `wsl -l -v` | 由根仓库 `scripts/image-model/` 恢复容器 |
| 文档链接、DesignRef 或映射失败 | `docs/architecture/code-map.md`、模块文件头 | 契约测试 |

## 事实来源与决策

事实冲突时依次采用：运行代码和测试结果、Accepted ADR、架构文档、设计文档、计划、追踪器、
历史资料。历史资料只解释背景，不覆盖当前设计。

- `docs/standards/` 是工程治理规则的唯一事实源，具体采用[文档治理规范](docs/standards/doc-governance.md)、
  [ADR 治理](docs/standards/adr-governance.md)、[代码规范](docs/standards/code-standards.md)、
  [临时目录与数据存储规范](docs/standards/storage-conventions.md)、
  [测试架构与门禁](docs/standards/testing.md)、
  [跨项目协作流程](docs/standards/cross-project-collaboration.md)；机器绑定事实见
  [本地开发环境](docs/guides/local-dev.md)。
- 任务按[开发指南](docs/guides/development.md)的 A/B/C/D 分类、计划准入与并发规则推进；台账字段与
  状态以 todo 为准，关闭按文档治理规范。A 类日常操作不新增任务或独立计划；D 类发布、受保护环境
  与大规模数据操作必须有计划、备份、回滚和完整差异复核。
- 外部模型/工具实验前必须冻结假设、样本、内容哈希、预算和采纳门槛；结果经 ADR 接受后才成为
  设计。

## 文档与代码追溯

具体格式、豁免和同步触发项以[文档治理规范](docs/standards/doc-governance.md)为准。`docs/architecture/` 是结果文档：
正文只声明设计状态与稳定关联文档，不记录实现状态、确认状态、日期、任务过程或运行现状。执行时先查
`docs/architecture/code-map.md`；职责或契约变化必须同步文件头、关联架构/设计和测试。架构变更
运行 `tests/contract/test_architecture_documents.py`，设计变更运行
`tests/contract/test_design_documents.py`，code-map 变化运行
`tests/contract/test_code_document_mapping.py`。

## 中文与注释

设计、计划、指南、模块/类/公共函数 docstring 默认使用中文。标识符、类型、API 字段和外部协议
名称保持英文。函数内部注释只说明业务约束、异常原因、不变条件、性能或安全风险。

## 工作区边界与跨项目协作

本仓库（Axiom-Flow）是独立 git 仓库；本仓库 agent 的唯一合法工作区仍是本仓库，QED-Engine 根仓库与
QED-Tracker 对本仓库 agent 一律**只读**（理解契约与联调上下文），禁止任何文件写入和任何 git 命令（含只读
`status`/`log`/`diff`），不得逐次授权豁免。用户口头指令
（如「改造 QED-Engine 某服务」）不豁免本边界；对根仓库的代码改动必须由根仓库自身执行。
反向的根仓库 agent 默认仅可读取本仓库与修改文档；用户明确委派根侧执行并在根承载计划记录授权后，
可在委派范围内修改本仓库源码、测试与配置（文档默认可写）（根 ADR 0043），但子项目 git 仍绝对禁止。
跨项目请求的接收（评审 → 执行 → 回执）与发起流程见
[跨项目协作流程](docs/standards/cross-project-collaboration.md)。误写入根仓库时立即登记
todo 并请求用户协助回滚。

工作区目录、缓存、日志、数据根与测试落位统一按
[临时目录与数据存储规范](docs/standards/storage-conventions.md)执行；本仓库不含前端。

**技能正本两处受管目录**：`.qoder/skills/`（Qoder 端）与 `.dsh/skills/`（DSH 端，扫描 rank 100），
均以内容模式白名单入库、其余本机面忽略；两端各自演进、不互为镜像，靠「同骨架、受控差异」约束
（差异只在作用域、编号与本机实测事实三类，骨架不动）。机器绑定事实见
`docs/guides/local-dev.md`「Agent 工具层（DSH 端）」节。

## 变更分级与边界（AI 开发守则）

本项目以**文档控制代码**：先文档后实现，实现完成后文档与代码同步收口。任何改动先按下表
定级，再按[开发指南](docs/guides/development.md)六步模式执行；**未定级不实施**，无法判定时
询问用户。

| 变更对象 | 定级 | 前置动作 |
| --- | --- | --- |
| `docs/architecture/`（固定架构：overview、api、database-design、code-map 等） | 大修改 | 先建 todo 任务 + `plans/` 计划，评审后才动文档与代码 |
| `docs/` 目录结构（新建/删除/移动目录或治理类目） | **阻止项** | 默认阻止；仅用户明确同意且建 todo + `plans/` 计划后执行 |
| `docs/design/` 大变更（新增/重写设计契约） | 大修改 | todo + `plans/` 计划，评审确认后晋升 |
| `docs/design/` 小修/bug | 小修改 | 登记对应长期台账（无则新建）并补设计文档，不单独立项 |
| 一般小改（措辞、链接、错别字、无行为修正） | 豁免 | 差异 + 验证记录承接，不入 todo |
| `standards/` 实质规则变更 | 先立 ADR | 按[文档治理规范](docs/standards/doc-governance.md)新增 ADR |

任务工作类型（A 日常小规模源码/文档/数据、B 新功能或多步变更、C 外部依赖或实验、D 发布/受保护
环境/大规模数据）与计划准入见[开发指南](docs/guides/development.md)；两类维度正交，均须遵守。

## 分支与完成门禁

- `main` 保存已经确认的稳定基线，`develop` 承接后续开发（决定已吸收至
  [ADR 0014 归档件](docs/history/adr/v2/0014-develop-branch-rename.md)，`release` 为旧名）；
  开始实现前先确认当前位于 `develop`。历史资料与已关闭台账里的 `release` 字样按当时记录保留。
- 普通开发提交和推送进入 `develop`。只有用户明确要求并完成适用门禁后，才把 `develop` 合并回
  `main`；不得隐式创建标签或 GitHub Release。
- 本仓库无远端 CI，本地门禁是唯一门禁（`pytest tests -q` + `ruff check src tests`）；直接推送
  `develop` 或合并回 `main` 前必须完成本地门禁。

### 完成检查

结束任务前逐项确认：

1. 实现与当前 Accepted 设计/ADR 一致，未恢复 Superseded 或 Historical 契约。
2. 受影响模块、DesignRef、code-map、设计和测试已经同步，`project-status.md` 已按需刷新。
3. 架构与设计触发项已同步正文与 Mermaid，语义、映射、链接和适用回归/冒烟测试通过。
4. 可复现失败已进入 todo；外部依赖失败有证据、恢复条件和责任位置。
5. D 类操作已经完成备份、回滚和完整差异复核，没有隐式执行。
6. 收口顺序完整（见[文档治理规范](docs/standards/doc-governance.md)）：承载文档写结论 → todo 行
   压缩并移出 → completed.md 迁移 → plans/index.md 登记 Retain/Delete → project-status 按需刷新 →
   门禁全绿。
7. 未越界：对 QED-Engine 根仓库 / QED-Tracker 只读，无任何写入；误写入已登记并请求回滚。
