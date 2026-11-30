<!-- HIST-SUMMARY
任务ID：REQ-139
主题：2026-11-25-req139-kp-page-batch-and-node-create
结论：Achieved
关闭日期：2026-11-26
承接文档：api.md（端点契约正本）、database-design.md（af_pages 列与不变式）、parsing-pipeline.md（取证版本与产物布局）
-->

# REQ-139 批量取页（kp-page-batch）

状态：Completed
任务类型：B
最后更新：2026-11-26
关联 ADR：[ADR 0006](../../adr/v2/0006-ledger-plan-carrier-contract.md)／[ADR 0011](../../adr/v2/0011-ledger-one-row-per-task.md)／[ADR 0013](../../adr/v2/0013-ledger-row-three-elements.md)（承载与台账）、[ADR 0016](../../../adr/0016-af-family-rebuild-into-four-tables.md)（四表形状封闭）
关联设计：[api.md](../../../architecture/api.md)（端点契约正本）、[database-design.md](../../../architecture/database-design.md)（`af_pages` 列与不变式）、[parsing-pipeline.md](../../../design/parsing-pipeline.md)（取证版本与产物布局）
关联 Tracker：docs/trackers/completed.md（PLAN-046 关闭行；承载根侧请求 REQ-139 的 C7；N3 已取消）
归档判定：Retain（用户 2026-11-26 裁决归档；Git 锚点跳过；根侧回执由用户确认）

## 目标与成功标准

**目标**：承接根侧 REQ-139 的 C7，把同一本书的多次单页请求变成一次多页请求。W0~W3 已完成，功能、回归、根侧回执确认与归档裁决均已收口。

1. **C7 批量取页**：一次请求可取同一本书的多个已解析页，页数上限、缺页与未解析页的返回形状明确，且不越过可见版本与产物根边界。
2. **契约同步**：端点参数、响应与错误面先进入 `api.md` 和适用设计条文，运行时路由、契约测试与文档双向对账一致。
3. **N3 边界**：不新增 `POST /api/v1/kp/nodes`，不在单本书下新增单个人工知识点；人工整套梳理另立需求与契约，不在本壳恢复。

成功标准条目化判据与关闭证据的正本在 `docs/trackers/completed.md` 的 PLAN-046 行；本壳保存已冻结形状、实施步骤与验证证据。

## 范围与非目标

**范围**：

- C7：批量页读取端点的请求模型、页集上限、可见版本选择、缺页／未解析页／产物缺失／坏产物的形状与响应计数。
- C7 的 `api.md`、适用条文、`code-map.md` 与单元／契约测试随步。

**非目标**：

- 不实现 N3 人工建点，也不为单本书新增单个人工知识点。
- 不设计人工整套知识点导入；该能力只有完整套需求出现时才另行立项。
- 不改四表形状、不加列、不改既有 `BlockType` 或 `gen_status` 域值。
- 不实现 PLAN-026 的 `removed`／`emphasis` 意图键。
- 不实现 REQ-163 课程级章总结端点。
- 不在本壳内重跑整本梳理、不操作模型服务、不运行共享 MySQL 写面。
- 不把根侧界面或根仓库代码改动纳入本仓。

## 前置条件

1. REQ-139 的 A 面与 N1／N2 已由 PLAN-025／PLAN-026 交付；C7 是本壳唯一实施项。
2. C7 属新增公共契约，必须先完成形状设计并更新 `api.md`，再写实现与测试。
3. 本壳从 PLAN-025 收口时承接 C7；PLAN-025 的 W9 真机窗口改判与 C7 实施互不替代。

## 裁决登记

- **C7 执行**：用户确认把“多次单页请求”变成“一次多页请求”。
- **N3 取消**：用户确认不做人工建点，知识梳理全部由 AI 生成；不允许在某一本书下新增一个知识点，人工能力只有已经梳理完整套知识点时才另议。
- 原请求的「章页区间加列」条件项已作废，不在本壳恢复。

### W0 冻结形状

- **入口**：`POST /api/v1/books/{book_id}/pages/batch`，请求体 `{ "page_nos": [...] }`；只读语义，不触发模型、不写库。
- **页集**：JSON 整数、1–32 个、互不重复；任一页号小于 1 或大于 `af_books.page_count`、空集、重复、超上限、未知字段均整体 422，响应页序＝请求页序。
- **版本**：一次请求只调一次 `_read_scope`，响应回显实际 `job_id` 与既有 `scope`（`legacy`／`active`）；未激活的 `partial`／`failed` 版本仍按 PP-22 读取，不另立严格 active 读法。
- **逐页准入**：只接受该作用域 `af_pages.status='parsed'` 且 `p<NNNN>.blocks.json`、`p<NNNN>.md` 都在位并可读的页；无页行＝`missing`，未解析行＝`not_parsed`，缺任一产物＝`artifact_missing`，产物不可读或校验失败＝`invalid_artifact`。不拿根视图补缺，也不静默改判 DB。
- **响应**：请求级错误用既有 HTTP 错误形状；请求合法时整体 200，逐页 `{page_no,status,parse_status,data,error}`，成功行 `status='ok'` 且 `data` 为既有 `PageData`，失败行 `data=null`；`requested`／`ok`／`failed` 给本批计数。
- **兼容**：批量与单页共用改判、Markdown、edits、家具标记投影；既有 `GET /pages/{page_no}` 的校验、异常、DB 状态门与 `image_url` 字面量不变。

## 工作项

| 编号 | 工作项 | 状态 |
| --- | --- | --- |
| W0 | 形状设计：C7 定端点方法、页数上限、重复页／空页集／越界页规则、缺页／未解析页／产物缺失／坏产物响应与计数、可见版本回显 | 已完成（2026-11-25；裁值见上节） |
| W1 | 文档先行：把 W0 裁值写入 `api.md` 与适用条文，补端点对账守护的先红用例 | 已完成（2026-11-25；端点对账 `1 failed`，失败原因＝文档已声明而路由未实现） |
| W2 | C7 实现：批量页模型、可见版本页集读取、边界与逐页失败响应、契约测试与评审修复 | 已完成（2026-11-26；批量契约类 `21 passed`，单页异常兼容面另有守护） |
| W3 | 回归与回执：既有逐页读面与台账守护零变化，门禁通过后向根侧回执 | 已完成（2026-11-26；完整门禁全绿，根侧回执由用户确认，Git 锚点跳过，按 Retain 归档） |

## 验证与验收

- **C7**：单页与多页、空页集、超上限、重复页、缺页、未解析页、产物缺失、坏产物、越界版本各有会红用例；响应逐页可归因，不静默用根视图补缺。
- **版本**：一次请求只选一次可见版本，响应带回实际 `job_id`／`scope`，不另立严格 active 读法。
- **N3 边界**：运行时路由、`openapi.json` 与 `api.md` 均不得出现单点人工创建端点。
- **契约**：`api.md` 端点总表、运行时路由与响应模型双向一致；适用设计条文无第三种读法。
- **门禁**：`pytest tests -q` + `ruff check src tests`；涉及持久化语义时，MySQL 集成层另经用户批准后执行。

### 当前验证读数（2026-11-26）

- TDD 红灯：端点文档对账 `1 failed in 0.95s`；批量 happy path 因路由未注册得到 405，`1 failed in 1.63s`。
- 定向绿灯：`TestPageBatchEndpoint` `21 passed in 7.69s`；此前既有单页、家具、页清单、partial 版本、版本读取与端点文档回归 `25 passed in 8.30s`。
- 独立评审的重要发现已修复并回归：冷缓存家具扫描遇不可读 blocks 时，批量请求跳过该扫描页、请求页仍逐页归因；I/O 容错仅对批量开启且不缓存降级结果，既有单页异常面与恢复后的完整家具标记不变。
- 已覆盖严格整数（拒绝 `true`／`1.0`）、恰好 32 页、legacy 有效产物、active 缺行不取根视图产物等边界。
- 文档治理、架构与设计契约：定向 `67 passed in 0.89s`；收口复跑全部契约 `366 passed in 53.40s`。
- 最终完整门禁：`pytest tests -q`＝`1762 passed, 18 skipped in 84.70s`；`ruff check src tests`＝`All checks passed!`（均为 `QED_TEST_MYSQL=0`）。
- 未启用 MySQL 层、未调用模型、未写运行库、未提交或推送；工作树包含其它会话的在途改动，本轮未触碰其归属。

### 根侧回执（用户已确认，未写根仓库）

- REQ-139 C7 已由 Axiom-Flow 实现：`POST /api/v1/books/{book_id}/pages/batch`，请求 `{"page_nos":[...]}`；1–32 个唯一 JSON 正整数，一次选版并回显 `job_id`／`scope`，合法请求整体 200，逐页返回 `ok`／`missing`／`not_parsed`／`artifact_missing`／`invalid_artifact`。
- 成功页为既有 `PageData`；失败页 `data=null`，`requested`／`ok`／`failed` 可核对。N3 人工建点未实现，`POST /api/v1/kp/nodes` 不存在。
- 本仓验证＝批量契约 `21 passed`、全部契约 `366 passed`、完整 pytest `1762 passed, 18 skipped in 84.70s`、ruff 全绿；未跑 MySQL 层或模型真机。
- 用户已于 2026-11-26 确认上述回执；根仓库零写入。提交号＝无（用户未授权提交），Git 锚点按用户裁决跳过。

## 回滚

- 代码回滚＝撤销 C7 端点及其模型／读取接线，既有逐页端点不受影响。
- 本壳零 DDL、零业务数据写入，无数据回滚。

## 关闭与归档

- 关闭条件＝W0~W3 全部有判定，C7 有契约、实现与回归读数；N3 取消裁决完整保留，均已成立。
- 用户 2026-11-26 裁决 **Retain**；Git 锚点跳过，不创建提交、标签或其它锚点。本壳归档至 `docs/history/plans/2026-11/`，关闭证据迁入 `completed.md`。
- 收口按 [任务生命周期](../../../guides/development.md)「计划生命周期」第 5 步六步顺序执行；根侧回执已由用户确认，根仓库零写入。

## 承载 REQ-139

**请求接收（QED-Engine 根仓库 REQ-139）**：A 面条文、N1 文本引擎、N2 在网形状已在前批交付或裁撤；本壳只承接 C7 批量取页。N3 人工建点经用户裁决取消，不在本壳恢复。原请求的「章页区间加列」条件项已作废。

- **目的**：给根侧批量拼章／逐页渲染提供合法本仓端点。
- **成功标准**：C7 单次多页可判，逐页结果可归因，版本作用域可见。
- **工作项**：W0~W3。
- **状态**：Completed／Achieved；C7 文档、实现、回归与完整门禁均已完成，根侧回执由用户确认，Git 锚点跳过，Retain 归档。
