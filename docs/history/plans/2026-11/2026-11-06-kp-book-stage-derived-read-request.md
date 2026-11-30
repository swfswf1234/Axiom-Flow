<!-- HIST-SUMMARY
任务ID：PLAN-029
主题：2026-11-06-kp-book-stage-derived-read-request
结论：Achieved
关闭日期：2026-11-07
承接文档：knowledge-analysis.md（KA-14 确认门、KA-27 流水禁作当前态判据、
-->

# 书级三态派生读数请求（kp-book-stage-derived-read-request）

状态：Completed
任务类型：B
最后更新：2026-11-07
关联 ADR：[ADR 0007](../adr/0007-parse-status-semantics.md)（进度与结局分列：书级「梳理到哪」不能靠批次流水反推）、
[ADR 0013](../../adr/v2/0013-ledger-row-three-elements.md)／[ADR 0018](../../adr/v2/0018-task-column-bound-and-progress-ban.md)（本行台账三列口径）、
[ADR 0016](../adr/0016-af-family-rebuild-into-four-tables.md)（本案零表零列，四表封闭与「当前态只有四个来源」照旧）
关联设计：[knowledge-analysis.md](../design/knowledge-analysis.md)（`KA-14` 确认门、`KA-27` 流水禁作当前态判据、
`KA-33`／`KA-41` 未定位披露与目录页判据、`KA-42` 读时派生先例、`KA-44` 四值类型）、
[api.md](../architecture/api.md)（④ 类 `kp` 端点形状）
关联 Tracker：docs/trackers/todo.md（PLAN-029 镜像行；请求出处＝QED-Engine 根仓库 REQ-156）
归档判定：Retain（三条件口径与「未定位只活在批次流水、当前态行无标记」的取证是任何后续整本完成口径改动的对照基线）

> **请求六项**：需求方＝QED-Engine 根仓库（REQ-156）；目标项目＝Axiom-Flow（8902）；接口面＝
> `GET /api/v1/books/{book_id}/kp` 响应新增一枚读时派生的 `stage` 对象（零 DDL、零新端点、零写库；
> 8900 对该腿是原样字节中继，根侧零改码）；评审方＝用户；执行方＝Axiom-Flow；验收标准＝本文「验证与验收」节。
>
> **本案性质**：根侧把知识点梳理屏的选书状态改为「未开始／梳理中／完成」三态颜色承载，其中「完成」取
> 用户裁定的严口径＝**目录在册行全覆盖 ∧ 未定位零枚 ∧ 所有章节知识点都确认完毕**。前两条的素材今天只在
> `af_kp` 行上（总结、确认位、锚点），第三条只在批次流水 `result.unlocated_outline_entries` 里点名、
> 当前态行不带标记，而根侧没有「列某书批次」的读面。故请求本仓在工作区读面补一枚派生读数，根侧只消费。

## 目标与成功标准

1. 每本书的整册工作区回包带一枚 `stage` 对象，五键齐备且为读时派生：`rows`、`endorsed_rows`、
   `blank_summaries`、`unlocated_rows`、`done`。既有键（`nodes`、`in_flight_batch`、`review_flags`）
   读数与形状逐字不变。
2. `done` 严格等于三条件合取：统计域内每一行 `summary` 非空、每一行 `confirmed=1`、未定位零枚；
   统计域零行时恒 `false`。任一条件不成立即 `false`，不得用「总结齐」「确认齐」单独代替。
3. 零 DDL、零新端点、零写库：不新增表列、不改迁移链、不写任何行；派生在同一次请求内完成，
   不引入逐行查询。
4. 未定位的判据与 `KA-33`／`KA-41` 的披露同义：锚点仍全部停在本书目录页的行计为未定位；
   锚点为空的**人工直填行**不在此列（它不是「条目没找到页」，而是「没有条目光凭」）。

## 范围与非目标

**范围**：

- `schemas.KpWorkspaceOut` 加可选 `stage` 与对应模型；`get_kp_workspace` 在既有 `nodes` 之后派生并返回。
- 一枚判据纯函数（统计域、三条件、四键计数），与 `node_type` 的派生共用同一份活行读数。
- `tests/contract/test_api_v1_contract.py` 的键闭集与四例断言；`tests/unit/test_knowledge_pipeline.py`
  的纯函数四例（零行／有行未确认／确认齐但存在未定位／三条件齐）。

**统计域（写死，避免日后漂移）**：该书 `af_kp` 中以 `gen_status='candidate'` 在册的活行，且
读时派生 `node_type` ∈ {`chapter`, `point`} 的行；`rejected` 行与在飞 `draft` 行不计，
`exercise` 与 `other` 两类附件行不计（它们按 `KA-39`／`KA-43` 不产出总结，若计入则任何带附件或
章末习题的书永不完成）。`rows` 即该域枚数；`blank_summaries` 数其中 `summary` 为空串者；
`endorsed_rows` 数其中 `confirmed=1` 者；`unlocated_rows` 数其中锚点全部落在本书目录页集合内者
（锚为空的行不计）。`done` ＝ `rows > 0 ∧ endorsed_rows == rows ∧ blank_summaries == 0 ∧
unlocated_rows == 0`。

**未定位的读数来源**：按 `KA-27`「流水只答发生过什么、禁作当前态判据」，**不**以批次流水
`unlocated_outline_entries` 的名字清单直接计数（人工事后把锚点改回正文页的行会永远被旧清单误判）。
可行素材是当前行自身的锚点与本书目录页集合：目录页判据与 `KA-33` 同一把（确定性条目腿），
实现取整本复算或只对这批行的锚点页复算，由本仓按开销定；口径只要求「与 `KA-33` 的页级复核同义」。

**非目标**：

- 不新增表列、不改迁移链；`af_books` 的两枚真列（种类与梳理结局）与书目列表三段读数是
  PLAN-028／ARCH-036 的**批次结局**语义，与本案不是同一维：本案判的是「人已逐行确认的当前态」，
  既不消费该列也不阻止其落地；两案若同批实施，`stage` 仍须**读时派生**，不得改成读结局列。
- 不改 `_endorsement_missing`（`KA-14`）：确认门放行空总结是既有判据，本案只把「空总结」计进
  `blank_summaries`，不改门的宽窄。
- 不改批次流水 `result` 的键闭集、不改 `KP_RESULT_KEYS`。
- 不做课程级或跨书聚合、不改根侧前端（都归根仓库）。
- 不新设端点；不加「列批次」读面（本案不需要批次号）。

## 前置条件

1. 根仓库 REQ-156 行与其承载壳可读（请求出处与三态口径正本在根侧，本仓不复制其措辞）。
2. 现网基线（根侧 2026-11-06 只读读数）：入选项两本书 b05（317/317，在册 118 行、空总结 111、
   确认位全 0）与 b07（439/439，在册 92 行、空总结 39、确认位全 0）——落地后两本皆应为
   `done=false`。
3. 人工确认腿属写库，按根侧约定一律人工发令；本案验收的「三条件齐」一例在单元测试里用构造数据
   证明，真机点亮路径不在本案的发令面内。

## 工作项

| ID | 工作项 | 状态 |
| --- | --- | --- |
| W1 | 判据纯函数＝统计域取活行与 `node_type`、四键计数、`done` 三条件合取；未定位按当前锚点与目录页集合判，四例单测 | 已完成（`orchestrator/knowledge.py:BookStageReading`／`book_stage_reading`／`book_toc_pages`；四例在 `tests/unit/test_knowledge_pipeline.py::TestBookStageReading`。本项先于本稿落地＝PLAN-028 W10 的配套模式「目标教材整本绿」门直接复用同一函数，故受理面 `accept_kp_job` 已在用它） |
| W2 | 读面接线＝`KpWorkspaceOut.stage` 与 `get_kp_workspace` 的派生调用；既有三键逐字不变 | 已完成（`schemas.py:KpStageOut`／`KpWorkspaceOut.stage`＋`api/main.py:get_kp_workspace`：行集复用同一次 `list_for_book`，目录页集合只从本版批次流水取一次，零写库） |
| W3 | 契约与文档＝`test_api_v1_contract.py` 断言 `stage` 五键、类型与零行 `false`；`api.md` ④ 类端点表随步 | 已完成（先红后绿：新增 `TestKpStageReading` 四例，首跑 `KeyError: 'stage'` 四红；`api.md` 工作区回包与 `KA-58` 随步） |
| W4 | 回执＝在本行与根仓库 REQ-156 行登记最终形状与两侧读数 | 已完成（回执正文见下节；本仓不写根仓库文件，由根侧自读登记） |

## 2026-11-07 交付读数

- **最终形状**：`GET /api/v1/books/{book_id}/kp` 的 `stage`＝
  `{"rows": int, "endorsed_rows": int, "blank_summaries": int, "unlocated_rows": int, "done": bool}`；
  统计域与三条件合取按本稿「统计域」节，判据本体晋升为 `KA-58`。既有 `nodes`／`in_flight_batch`／
  `review_flags`／`exercise` 逐字不变。
- **本地读数（8902，桩引擎）**：
  - 零行书：五键齐、四计数 0、`done=false`；
  - 两行（章＋点）皆非空总结、皆 `confirmed=1`、锚在正文页且本版目录页为 `[1,2]`：`done=true`；
  - 一行空总结：`blank_summaries=1`、`done=false`；
  - 一行锚在目录页 p1：`unlocated_rows=1`、`done=false`.
- **目录页集合取不到时的口径**：`done` 恒 `false`（宁可黄、不假绿）；本仓不因取不到集合改判零行。
- **两侧读数**：本仓（8902）自带 `stage` 后，根侧 8900 的读时派生兜底按「AF 自带 `stage` 时原样让位」
  自动退场，不构成第二事实源；根侧无需改码。本仓未写根仓库任何文件。
- **门禁**：`pytest tests -q` 全绿、`ruff check src tests scripts` 全绿；无 DDL、无迁移、无新端点。
- **回执去向**：根仓库 REQ-156 行由其自读本稿登记关闭；本仓 todo 的 PLAN-029 镜像行随之迁入 `completed.md`。

## 过程与证据

- 2026-11-06 **立项取证（根侧只读，证据件在根仓库）**：
  - 未定位只在批次流水点名：`orchestrator/knowledge.py` 的 `unlocated_outline_entries`（`KA-33`／
    `KA-41`），当前态行无标记；批次读面只有 `GET /books/{book_id}/kp-jobs/{gen_batch}`，无「列某书批次」。
  - 确认门放行空总结：`db/repositories.py` 的 `_endorsement_missing` 只判可回指，`role`／`type`／
    `summary` 允许空——「全部确认」不蕴含「总结全覆盖」，两条件必须各算。
  - 8900 零改码依据：`kp` 腿是原样字节中继，新键自动随体走。
  - 三态口径与边界（按本算／②不能替③／绿色等回执）正本在根仓库 REQ-156 承载壳。

## 验证与验收

| 判据 | 验收方式 |
| --- | --- |
| `stage` 五键齐且类型正确 | 契约测试：整册工作区回包含 `stage`，`done` 为布尔、四计数为非负整数 |
| 三条件严口径 | 单元四例：零行 `false`；有行且空总结 `false`；确认齐但存在未定位 `false`；三条件齐 `true` |
| 既有读数不变 | 同一请求的 `nodes`／`in_flight_batch`／`review_flags` 与改动前逐字段相同 |
| 零 DDL | 迁移目录与 `AF_TABLES` 零差异 |
| 全量门禁 | 本仓 `pytest` 全量通过，且新增断言在改动前先红 |

## 回滚

删 `stage` 模型与派生调用、撤回测试断言即可；零数据变更、零迁移，回滚无残留。

## 2026-11-06 需求方现状（根侧收尾后补登）

- 根侧 REQ-156 已按用户令文（「只关心前端显示和AF完成后的逻辑」）收尾，关闭结果 Achieved。
  **AF 回执未到期间的阻塞需要已由根侧兜底解除**：8900 对工作区回包做读时派生 `stage`（同一统计域
  与四条件合取；未定位按本书目录批次的 `outline_toc_pages` 判定，取不到该集合则整枚不补——宁可黄、
  不假绿），AF 自带 `stage` 时原样让位。本稿价值因此转为「判定单一事实源落在 AF 手里」：`stage`
  落地后根侧兜底自动退场，不构成第二事实源；本稿不必赶工。
- 用户 2026-11-06 同日另裁：习题集（如数学分析习题集）应按习题切分与梳理，不走知识点详情总结；
  该书种的整本完成口径归 AF 的 `doc_kind`／习题链（根侧 REQ-154 已登记请求），本稿统计域
  （仅 `chapter`／`point`）在习题书上的语义以该链为准。
- 本稿 W1~W4 的状态与关闭仍归 AF 会话；根侧不再催收。

## 关闭与归档

- 关闭条件＝W1~W4 逐项达成且根侧 REQ-156 收到回执。
- **2026-11-07 关闭判定＝Achieved**：W1~W4 逐项达成（W1 的纯函数与四例先于本稿落地并被受理面复用，
  W2~W4 本批交付）；回执正文成文于上节，根侧 REQ-156 由其自读登记。判据本体已按 `doc-governance.md`
  晋升为 `knowledge-analysis.md` 的 `KA-58`（编号从在册最大号起）。归档判定 Retain，理由见首节。
