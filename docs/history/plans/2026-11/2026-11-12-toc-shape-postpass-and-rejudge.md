# 目录行层级与身份确定性后置＋既有行改判腿（toc-shape-postpass-and-rejudge）

状态：Completed
关闭结果：Achieved
任务类型：B
最后更新：2026-12-25
关联 ADR：[ADR 0004](../../../adr/0004-model-boundary-and-pipeline-ownership.md)（模型生命周期归 8900、管线归本仓）、
[ADR 0015](../../../adr/0015-db-single-source-for-readiness.md)（就绪单源）、
[ADR 0018](../../adr/v2/0018-task-column-bound-and-progress-ban.md)（列宽与进展禁写）、
[ADR 0021](../../adr/v2/0021-active-task-id-and-section-order.md)（活跃 REQ 直接承载）
关联设计：[knowledge-analysis.md](../../../design/knowledge-analysis.md)（`KA-35` 目录正腿的层级口径、
`KA-39` 身份位、`KA-62` 三级细目折入）、[api.md](../../../architecture/api-contracts.md)（`kp` 路由与响应形状）
关联 Tracker：docs/trackers/todo.md（REQ-164 已于 2026-12-25 按 Achieved 关闭移入 completed.md；PLAN-035 仅作历史别名；请求来源＝QED-Engine 根仓库 REQ-164）
归档判定：Retain（保留层级后置、身份兜底、改判腿契约推导、审查修复与真机窗口豁免裁决证据）

**执行分工**：需求方＝QED-Engine 根仓库；目标项目＝Axiom-Flow；接口面＝`af_kp` 目录行成行后置
（`depth`／`meta.toc_role`／`meta.toc_kind`）与既有行改判腿（`PATCH /api/v1/kp/nodes/{node_id}`
扩字段或等价端点，最终形状由本仓定）；评审方＝用户；执行方＝Axiom-Flow；验收标准＝本文件
「验证与验收」节与台账行 REQ-164 的成功标准。

**时间盒**：用户要求本修复耗时不得超过 600 秒。代码实施与自动门禁累计计时，起点为
2026-11-26 的 Unix epoch `1795673345`，到点立即停止并报告已完成项与剩余项，不默认延长。
b14 基线读取、改判 demo、模型重跑与四本源行／根侧投影回归归人工验收窗口，单列不计入代码实施
与自动门禁耗时；代码与自动门禁阶段不启用 `QED_TEST_MYSQL=1`、不写运行库。2026-11-26 用户另行授权
真实模型 dry-run，只读样本并在内存后置，不写业务表；8900 统一调用账按既有机制追加。

## 目标与成功标准

**目标**：目录腿的模型整理行不再原样入库——`level` 与身份位在成行前过一遍确定性后置，让
`§N` 行按书序归节、节下纯编号细目按 `KA-62` 折入、书级附件按名字标 `reference`；并给已在册的
错判行一条就地改判的腿，使 b14 这类历史数据无需整本重解析即可修正。

1. **S1 层级后置**：模型整理行的 `level` 再过 `normalize_entry_levels`（与确定性条目腿同口径）；
   b14 重跑后「§3. 函数的三角展开式的唯一性」为 `depth=2` 且父＝「二十章 傅里叶级数 (续)」，
   「746.～751.」六条纯编号细目在 candidate／可见面零行（允许 `rejected` 留痕），
   `result.folded_sub_items` 覆盖 6 条。
2. **S2 身份兜底**：`llm:toc` 行在模型未给身份位时按名字集合派生（练习题标签优先、编号起头
   豁免；含子目的附录也归附件，`KA-68` 的结构第二趟只兜「无内容子行」）；b14「附录 极限的一般
   观点」为 `toc_role=reference`／`toc_kind=appendix`，「索 索引」仍 `reference`／`index`，`§N`
   行不被误判成附件。
3. **S3 改判腿**：`confirmed=0` 的目录行可就地改判 `depth`／`toc_role`／`toc_kind`（父子重挂
   同时生效），本应折入的纯编号子行置 `rejected` 不物理删；`confirmed=1` 行改判请求被拒并点名；
   不触发整本重解析、零 ALTER。
4. **S4 回归**：b05／b12／b13／b18 目录行集合、身份位与批次账本键集与改造前逐行相等；b14
   屏上 §3 为知识点、附录为其他；本仓门禁全绿。根侧读时投影在新形状下逐行回归，不预设恒等；
   b12／b18 的既有投影差异必须单独解释，不得以“源侧修复”替代投影回归。

成功标准条目化判据的正本在 `docs/trackers/todo.md` 的 REQ-164 行，本壳只承接拆解与证据。

## 范围与非目标

**范围**：`_cleaned_model_entries` 之后的确定性后置接线、`_outline_identity` 的模型行身份兜底、
既有行的改判写入腿、`KA-35`／`KA-39` 条文与 `api.md` 随步、单测与 b14 重跑读数。

**非目标**：不改提示词、不增加模型调用次数、不改点腿／内容腿／批次键集；不做多语言模板；
不物理删行、不加列（`depth` 与 `meta` 两键现状即可承载）；根侧的读时投影与共享表清理归
QED-Engine，不在本仓实施。

## 前置条件

1. 目录腿正腿与回落腿、`fold_numbered_sub_items`（`KA-62`）与身份位（`KA-39`）已落地（PLAN-025／
   PLAN-031／PLAN-032 在册）。
2. b14（`mathanalysis-b14`，微积分学教程 Vol.3）已有目录批读数；根侧请求稿已归档：
   QED-Engine `docs/history/plans/2026-11/2026-11-12-af-toc-shape-postpass-and-rejudge-request.md`。
3. 零 DDL：`af_kp.depth` 列与 `meta.toc_role`／`meta.toc_kind` 两键现状可承载；改判腿不扩
   `gen_status` 闭集（作废沿用 `rejected`）。
4. 新增文档须同步本仓文档白名单与 `pytest tests/contract`。

## 接口契约（拟）

```
PATCH /api/v1/kp/nodes/{node_id}          # 既有端点扩字段（首选）或等价的一次性重判端点
request  {"depth": 1|2?, "parent_id": str?, "toc_role": "knowledge"|"reference"?,
          "toc_kind": ""|"front_matter"|"back_matter"|"symbol_table"|"appendix"
                      |"bibliography"|"index"|"exercise"?, "if_rev": int?}
成功     200 行回显（与工作区同形）
拒绝     404 行不存在 / 409 if_rev 冲突 / 422 confirmed=1 行不可改判 / 422 取值越界
```

说明：`depth` 与 `toc_role`／`toc_kind` 只对 `node_kind='outline'` 且 `confirmed=0` 的行开放；
`depth=2` 时 `parent_id` 必填且须指向同书 `depth=1` 的行；`toc_role`／`toc_kind` 落 `meta`，
不进独立列。若本仓判断「整批重判」比逐行 PATCH 更稳，可用一条重判端点替代，回执写明最终形状
与调用次数上界。

## 工作项

| 条目 | 内容 | 状态 |
| --- | --- | --- |
| W1a | **基线读数门**＝b14 工作区复核 §3 一级章、746~751 二级行、附录 chapter；归人工验收窗口 | 未跑真机基线（按用户 2026-12-25 裁决豁免作关闭前置；基线原始读数沿用 2026-11-12 请求快照） |
| W2 | 层级后置：模型整理行成行前过 `normalize_entry_levels`，`§N` 行归前一章；同批定稿写面纳入 `depth`，仍限同批 `draft`／`confirmed=0`且不递增 `rev`（`KA-40`）；单测覆盖 b14 形与「模型二级行为不动」 | 代码完成（2026-11-26 层级后置＋2026-12-25 父行解析缺口补齐）：`normalize_entry_levels` 与同批 `depth` 复写已接入，`_pipe_row` 现补收 `20 章.`／`第N章` 明写章标签按一级交书级归一；离线单测已验证章名清洗为 `二十章 傅里叶级数 (续)`、`§3` 二级挂对父、746～751 折入 6 条零行；真机重跑读数归 W5 人工验收窗口 |
| W3 | 身份兜底：`_outline_identity` 的 `llm:toc` 分支按名字集合派生 `reference`＋`toc_kind`（练习优先、编号起头豁免）；单测覆盖附录／索引／§N 三形 | 完成（2026-11-26）：模型目录行身份兜底已接入，定向回归通过 |
| W4 | 改判腿：`KpNodePatch` 扩 `depth`／`toc_role`／`toc_kind`，outline-only、`confirmed=1` 拒绝；`depth=2` 父须同书 `depth=1`，拒绝自指与子树环；子行原子作废入 `rejected`；`api.md` 与 `KA-35`／`KA-39`／`KA-40` 随步 | 完成（代码、单测、契约与条文均已交付，2026-11-27 审查项修复在册；真机 demo 按用户 2026-12-25 裁决豁免） |
| W1b | **改判 demo 门**＝W4 后用临时脚本修正 b14 一条目录行并回读；归人工验收窗口 | 未执行运行库改判 demo（按用户 2026-12-25 裁决豁免作关闭前置；改判端点行为由契约与单测覆盖） |
| W5 | 重跑与回归：b14 目录腿重跑取 §3／746–751／appendix／索引读数；b05／b12／b13／b18 行集合与批次键集逐行对拍；`pytest tests -q`＋`ruff check`。模型重跑、四本源行与根侧投影回归单列 | 离线回归与门禁已完成；真机重跑、四本源行与根侧投影真机对拍按用户 2026-12-25 裁决豁免作关闭前置（见「关闭与归档」逐 S 说明） |

## 过程与证据

- 2026-11-26｜定向真实 dry-run 结果：只取 b14 版本 `43c7023f79b9` 第 11～12 页，走 `toc_entries`
  逐页整理通路并在内存后置；这不是完整 `build_outline`／`toc_page` sequential 全本重跑。两页各发一次，客户端
  180 秒超时；两页原始请求随后分别在 8900 账本形成唯一 success（调用 2199／2200，`qwen/qwen3.5-9b`，
  482,983／496,609 ms）。按原始 prompt 逐字匹配账本恢复，未自动重发；实验不创建 AF 数据库会话、不写
  业务表，仅统一调用账追加两行。完整请求、回包、源文件哈希与判据落 `tmp/plan035_b14_dry_run_20261126.json`。
- 2026-11-26｜dry-run 判据＝11／12 通过：解析 28 行、可见 22 行、目标细目折入数＝6（非全书
  `folded_sub_items` 总额）；§3 为二级，
  746～751 在 candidate／可见面零行，附录为 `reference/appendix`，索引为 `reference/index`，§N 未误判附件。
  **唯一未达成＝§3 父章**：第 11 页模型原始行为 `20 章.|474|二十章 傅里叶级数 (续).... 474`，
  `_pipe_row` 只接受层级 `1`／`2`／`3`，该父章行被丢弃，§3 的 `parent_id=None`。这是真实模型协议缺口，
  不是 `normalize_entry_levels` 的归一结果；本轮未擅自放宽解析契约或重发模型，S1 保持未完全达成。
  临时脚本首轮导入错误发生在出站前，后续遍历与计数器错误已修正；脚本问题不冒充模型结果。
- 2026-11-26｜代码交付：W2／W3／W4 的确定性层级后置、模型身份兜底与目录改判腿已落地；定向回归通过（MySQL 层未启用）。全量自动门禁复跑为 `QED_TEST_MYSQL=0` 下 1823 passed／18 skipped，Ruff 全绿。W1a／W1b 真书窗口、W5 四本源行重跑与条文同步仍在册，本计划保持 In Progress。
- 2026-11-27 独立代码审查（只读）：PLAN-035 部分无 Critical，但有三处 Important——已有二级行仅改 `parent_id` 时未按有效 `depth=2` 校验父级；`toc_role`／`toc_kind` 分字段校验会留下 `knowledge+appendix` 矛盾组合；`depth:null` 可写入且读侧按章处理。W1a／W1b／W5 仍未交付，真实 dry-run 的「20 章.」父行缺口未解。结论：PLAN-035 维持 In Progress，相关改动作为 WIP 暂缓，不随知识梳理轮合并 `main`。
- 2026-11-27｜独立审查 Important 修复读数（严格 TDD；未提交、未跑全量 tests／ruff）：A 新增「旧二级行只改父」与「身份位按旧行＋patch 合并」反例，红灯 `7 failed, 2 passed`，最小实现后同组含正向用例 `12 passed`（另守历史坏父不阻挡仅改摘要：该兼容用例先红后绿）；B 显式 `depth:null` 红灯 `1 failed`，模型层拒绝后含缺席兼容用例 `2 passed`；D 仓储确认位／种类守卫误分类红灯 `2 failed, 1 passed`、API 竞态误报 409 红灯 `2 failed`，分别修复为刷新最新行后区分可改判行的 rev 冲突与保护失败，绿灯 `3 passed`／`2 passed`。整类回归 `TestKpCurationEndpoints=72 passed`、`TestKpRepository=14 passed`。`api.md` 与 `KA-35`／`KA-39` 已同步；W1a／W1b／W5 与真实 dry-run 父行缺口仍保持未完成，本计划不关闭。
- 2026-11-27｜其余缺陷与最终定向读数：C 的 update／commit 失败孤儿文件回收红灯 `3 failed`，修复组 `5 passed`、课程导读三文件 `50 passed`（证据追加到 PLAN-034 归档壳，不改历史关闭判据）；E 的 MySQL 账本 DDL 自增计数假红复现为 `1 failed, 3 passed`，仅归一化 `AUTO_INCREMENT` 计数后 `5 passed`（单独串行运行，未与任何测试并行）。最终非 MySQL 定向回归 `TestKpCurationEndpoints + TestKpRepository + 课程导读三文件` = `136 passed, 18 warnings`；本次变更的 8 个 Python 文件定向 `ruff check` = `All checks passed!`。未跑全量 tests／ruff，未访问真实 dataset、运行库或真实模型，未提交。A～E 无已知代码阻塞；W1a／W1b／W5 与真实 dry-run 父行缺口仍未完成，PLAN-035 保持 In Progress。
- 2026-11-27｜层级归一补修证据：二次独立审查指出 `_normalize_model_levels` 只应用 `1→2`，会漏掉模型把章／书级附件报成二级时应有的 `2→1`。新增模型章行二级回归先红，现改为完整采用 `normalize_entry_levels` 结果；同时保留显式三级及以上行，避免整套归一把细目压成二级，并修正一条把“第2章”故意报二级的旧父级用例，使其仍验证真正的二级节。定向回归 `72 passed`，文档契约 `396 passed`，全量 `1848 passed, 18 skipped`，Ruff 全绿，MySQL 集成 `17 passed`。W1a／W1b／W5 与真实 dry-run 的“20 章.”父行缺口仍未完成，PLAN-035 保持 In Progress。
- 2026-11-27｜最终独立复审修复：附件单独出现不得触发书级层级归一；新增无明写章号＋附录回归先红，归一触发改为仅明写章号，组合定向回归 `73 passed, 19 warnings`。`KA-35`／`KA-40` 与仓储 `repoint_draft_outline` 文案同步层级后置及同批 `depth` 写面。最终串行门禁＝文档契约 `396 passed`、全量 `1849 passed, 18 skipped`、Ruff `All checks passed!`、MySQL 集成 `17 passed`、`git diff --check` 通过；未运行真实模型 smoke。W1a／W1b／W5 与“20 章.”父行缺口仍未完成，本计划保持 In Progress。
- 2026-11-25｜执行裁决：用户确认目录层级后置修正与历史行改判可做，但修复耗时不得超过 600 秒；
  本计划保留为 Accepted，尚未开始编码。根侧原请求稿已归档为 Not Applicable，本计划是 AF 侧源数据修复。
- 2026-11-25｜回归口径更正：根侧当前投影在 b12 会撤 6 行、b18 会撤 1 行，并非恒等；S4 改为
  源行与投影分别逐行回归，不把“AF 修好后投影自然恒等”写成既定事实。
- 2026-11-12｜请求来源：QED-Engine 根仓库 REQ-164（用户真机裁定 b14 两例错判）。根侧只读证据
  已随请求稿附：b14 原始读数 `afkp-d685914b98c8`（§3 一级章、page 519）、
  `afkp-40c9c30bdf27`～`afkp-e768cf93ba01`（746~751 二级行、父＝§3）、
  `afkp-58bc2d5a6665`（附录一级章、page 534）、`afkp-3159f8b489af`（索引已 `other`）；
  代码行号 `orchestrator/knowledge.py:1246`／`1514`、`normalize/toc.py:207／224／460`。
- 2026-11-12｜承接状态：待本仓排期；根侧读时投影为临时兜底，本仓落地后成为恒等（根侧不改代码）。
- 2026-11-12｜**与 `KA-68` 的边界**：其结构第二趟只把「没有内容子行」的一级知识行降 `other`；
  b14 附录带 752–762 十一枚知识点子行，因此仍是 `chapter`。本计划 S2 补的是**按名字**的附件判
  （含子目的附录也归 `reference`），并**不改** `KA-68` 的结构判据；两趟判序＝先结构降 `other`、
  再按名字补 `reference`，同判为附件时不重复计数。
- 2026-11-12｜**内容切分核验（根侧已做，结论＝切分无错）**：b14 细目行页区间逐行连续且与题名
  对应（746 519–522 … 751 531–533；752 534–535 … 762 548–550），§3 与附录的父行总结已综合其
  全部子目。因此 W5 重跑只为修正层级／身份，不因「正文切错」重写总结；但改判后父行
  `page_start/page_end` 只落首页（§3＝519、附录＝534）需随之重算为子目区间的最小／最大页，
  否则详情面读源只显示首页——请在 W4 改判腿或 W5 重跑回执里写明这一项的落点。

- **2026-12-25｜根侧受委派补齐代码侧最后缺口（用户直接指令＋ADR 0043 授权，离线全绿、真机验收未跑）**：
  用户指令「评估 REQ-164 任务，查看这些应该怎么优化，如果简单易实现就将这个任务完成」。评估确认本行
  W3（身份兜底）、W4（改判腿）及 2026-11-27 审查 A～E 修复均已在工作树并有测试；唯一剩余代码缺口是
  `_pipe_row` 只认裸数字 `1`／`2`／`3`，把 b14 dry-run 真机出现的父章行 `20 章.|474|...` 当坏层级丢弃，
  导致 `§3` 归二后 `parent_id=None`。根侧授权记录在根仓 `REQ-205` 承载壳（`docs/plans/2026-12-03-capability-parsing-collaboration.md`
  「过程与证据」2026-12-25 条），委派范围仅限 `_pipe_row` 章标签解析与测试、文档条文同步；全程零子项目
  git、零提示词改动、零 ALTER、零运行库写入、零真实模型调用、零 dataset 读取。
  - **TDD 先红后绿**：新增 `test_chapter_label_level_field_is_kept_as_level_one`（网关 `_pipe_row` 收
    `20 章.`／`第21章` 为一级，仍拒 `20 节`／`4`）与 `test_chapter_label_pipe_row_produces_parent_for_section_and_folds_numbers`
    （原始竖线串经 `_pipe_row`→`build_outline` 全链路）。修改前两测均红（`二十章` 父行不在 `by_name`、
    网关只解出 1 行）；最小修改 `_PIPE_CHAPTER_LEVEL` 正则后两测转绿，相关回归 5 passed。
  - **文档同步**：`knowledge-analysis.md` 的 `KA-37` 层级段口径与 `architecture/code-map.md` 引擎目录描述
    已同步（`api-contracts.md` 改判契约此前已同步，无需再改；父行改判后 `page_start/page_end` 由 `KA-42`
    读时重算自动覆盖子目区间，非落库列）。
  - **离线门禁实测**：`pytest tests/contract tests/unit/test_engine_kp_gateway.py tests/unit/test_knowledge_pipeline.py`
    ＝**989 passed**；全量 `pytest tests -q`（`QED_TEST_MYSQL=0`）＝**1859 passed, 18 skipped, 5 errors**，
    5 个 error 全部为存量无关问题——`tests/unit/test_wholebook_probe_holder.py` 硬编码加载不存在的临时探针
    `tmp/live_wholebook_req086.py`（与目录腿改动无关，本次未触碰）；`ruff check src tests --no-cache`＝
    **All checks passed!**。
  - **未冒充真机达成**：W1a／W1b／W5 需连真实 MySQL、发起 8900 模型重跑（2026-11-26 单页整理实测约 480s）并写
    `af_kp` 草稿行，按本壳「人工验收窗口」规则未在本轮离线执行。S1 的「b14 重跑后」真机读数与 S4 的
    四本源行／根侧投影对拍仍待真机窗口或用户显式豁免裁决，故本壳保持 `In Progress`、台账行改标 `待验收`。

## 验证与验收

- **单测**：层级后置（b14 §3 形、模型已给二级不动）、身份兜底（附录／索引／§N 三形）、改判腿
  （`confirmed=0` 可改、`confirmed=1` 拒、取值越界 422、子行入 `rejected`）。
- **真机**：b14 重跑目录腿后 `§3` 二级且父正确、746–751 零行、`folded_sub_items=6`、附录
  `reference/appendix`；b05／b12／b13／b18 目录行集合与批次键集逐行相等。
- **门禁**：本仓 `pytest tests -q` 与 `ruff check` 全绿并留输出；`pytest tests/contract` 对 `api.md`
  与 `KA-35`／`KA-39` 的断言同批更新。
- **回执**：向 QED-Engine 回执提交号、b14 读数与门禁输出，写入根侧承载壳的过程与证据节。

## 回滚

- 撤回后置与改判腿（单提交）即回旧形状；已在册行不被本次改动改写（改判是显式写入），
  根侧读时投影继续兜底，8903 行为不回退。
- 零 DDL、零迁移；`rejected` 行只作废不物理删，无需数据清理。

## 关闭与归档

**关闭结果：Achieved｜终态：Completed｜关闭日期：2026-12-25｜归档判定：Retain**

关闭依据：代码侧 S1～S4 全部落地并离线全绿；对未跑的真机 b14 重跑、改判 demo 与四本源行／根侧投影
对拍窗口，用户在 2026-12-25 明确选择「豁免真机重跑窗口，现在关闭」（比照 PLAN-034 经用户裁决免除
真模型 demo 按 Achieved 关闭先例）。以下逐 S 如实区分「代码与离线证据达成」与「真机窗口豁免未跑」：

- **S1（层级后置）**：代码与离线验证达成——模型整理行过 `normalize_entry_levels`，`_pipe_row` 补收
  `20 章.`／`第N章` 明写章标签为一级，书级归一后 `§3` 归二级、746～751 经 `fold_numbered_sub_items`
  折入。离线全链路测试证实：`二十章 傅里叶级数 (续)` 父行 `depth=1`、`§3` 为 `depth=2` 且 `parent_id`
  指向该父行、746～751 在成行面零行且 `folded_sub_items=6`；同批 `depth` 写面受 `KA-40` 四条件约束。
  真机 b14 整本重跑按用户裁决豁免未跑（不冒充真机新批次读数）。
- **S2（身份兜底）**：代码与测试达成——`llm:toc` 模型行按 `reference_role_for_name` 名字集合派生
  `reference`＋`toc_kind`（习题标签优先、编号起头豁免），离线断言附录 `reference/appendix`、
  `§N` 不误判附件；存量未重跑 b14 行由根侧 8900 读时投影继续兜底。
- **S3（改判腿）**：代码、契约与审查修复全达成——`PATCH /api/v1/kp/nodes/{node_id}`（`KpNodePatch`）
  支持 `depth`／`toc_role`／`toc_kind` 就地改判（落 `meta` 零 ALTER），仅 `outline` 且 `confirmed=0` 可改，
  有效 `depth=2` 父约束、自指与子树环拒绝、`knowledge+appendix` 矛盾组合 422、显式 `depth:null` 422，
  子行原子作废入 `rejected`；真机 W1b 运行库 demo 按用户裁决豁免未跑（显示区间由 `KA-42` 读时重算）。
- **S4（回归与门禁）**：离线门禁达成——契约＋两单测文件 **989 passed**，`tests/contract` **408 passed**，
  全量 `pytest tests -q`（`QED_TEST_MYSQL=0`）**1859 passed / 18 skipped**（另 5 个存量 error 全为
  `test_wholebook_probe_holder.py` 缺 `tmp/live_wholebook_req086.py` 临时探针，与本次改动无关），
  `ruff check src tests --no-cache` **All checks passed!**。b05／b12／b13／b18 真机重跑逐行对拍与根侧
  投影真机对拍按用户裁决豁免未跑（不声称投影已实测恒等；b12／b18 既有投影差异解释仍见 2026-11-25 更正条）。

收口去向：壳按 `Retain` 归档至 `docs/history/plans/2026-11/2026-11-12-toc-shape-postpass-and-rejudge.md`，
`docs/plans/index.md` 关闭登记与 `docs/history/plans/2026-11/index.md` 同步登记，todo 行原子移入
`completed.md`。跨仓回执写入根仓解析核心壳 `REQ-205`（`docs/plans/2026-12-03-capability-parsing-collaboration.md`
「过程与证据」2026-12-25 回执条），根侧 `cross-project-contracts.md` 同步源侧代码交付现状。全程未执行任何
子项目 git、未提交/推送 git、未写运行库、未读写数据根。
