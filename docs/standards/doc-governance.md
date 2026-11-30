# 文档治理规范

状态：Current
确认状态：已确认
最后更新：2026-11-30
治理对象：文档分类与事实边界、确认状态、体裁化元数据、代码追溯、任务关闭、版本末期整理与归档
依据：治理收敛决定（[ADR 0022](../adr/0022-governance-standards-and-trackers-convergence.md)），
固定文档体裁承继已吸收的 [ADR 0008](../history/adr/v2/0008-fixed-doc-form-and-metadata-genres.md)、
[ADR 0017](../history/adr/v2/0017-database-design-eight-chapter-skeleton.md)
关联测试：`tests/contract/test_document_structure.py`、`test_standard_governance.py`、
`test_fixed_document_form.py`、`test_markdown_links.py`、`test_code_document_mapping.py`、
`test_plan_governance.py`、`test_tracker_governance.py`

## 目的与边界

本标准规定 Axiom-Flow 各类文档保存什么事实、如何确认、如何从计划晋升，以及何时归档或删除。
同一事实只设一个维护位置，其他文档用链接指向。任务字段与状态以
[todo.md](../trackers/todo.md) 为准，任务分类、计划准入与并发的执行流程以
[开发指南](../guides/development.md) 为准，ADR 状态与归档以 [ADR 治理](adr-governance.md) 为准。

## 强制规则

### 文档分类与事实边界

| 位置 | 唯一职责 |
| --- | --- |
| 根 `README.md` | 项目定位、能力、技术栈与快速启动 |
| 根 `AGENTS.md` | Agent 执行总纲、标准映射、任务路由、边界与完成检查；只指引，不保存正文事实 |
| `docs/index.md` 与各目录 `index.md` | 当前文件导航；不保存正文事实 |
| `architecture/` | **架构结果文档**：当前系统结构、运行拓扑、对外契约与代码映射；只描述稳定结果，不保存任务过程、决策沿革或运行现状。文件集合固定为 index、overview、api-contracts、database-design、code-map |
| `design/` | 已评审确定的流程、状态、失败语义、质量门槛与验收契约；当前四篇由[设计索引](../design/index.md)登记 |
| `standards/` | 六份工程治理标准；入口[规范索引](index.md) |
| `adr/` | 活跃的长期决定、理由、后果与取代关系 |
| `guides/` | 可重复执行的开发、环境与运维步骤；含 development、local-dev、operations |
| `plans/` | 已批准且尚未关闭的执行合同，承载短期任务与长期任务；待评审设计随计划承载 |
| `trackers/` | 五份事实边界不同的台账、快照与导航，详见下表 |
| `history/` | 已吸收或已退出当前契约的 ADR、旧基线和选择性证据 |

| tracker | 唯一职责 | 禁止承载 |
| --- | --- | --- |
| [todo.md](../trackers/todo.md) | 全部未关闭任务的七列表、任务状态与唯一计划指针 | 进度、日期化裁决、门禁读数、关闭证据 |
| [completed.md](../trackers/completed.md) | 已关闭任务的六列历史账、关闭结果与证据 | 未关闭任务的新计划 |
| [project-status.md](../trackers/project-status.md) | 不超过 40 行的当前阶段、主线与快照 | 任务编号、端口清单、历史日志、表格 |
| [roadmap.md](../trackers/roadmap.md) | 尚未立项的能力方向与边界 | 已立项任务、状态、勾选项、计划链接 |
| [index.md](../trackers/index.md) | tracker 导航与职责说明 | 正文事实复制 |

跨项目契约以 QED-Engine 根仓库 `docs/` 为准，本仓库只链接不复制。AF 不另建 `goals/`；
8902 服务目标与能力方向指向根仓库 `docs/goals/8902-axiom-flow.md`。

### architecture 结果文档契约

- 文件集合固定为 `index.md`、`overview.md`、`api-contracts.md`、`database-design.md`、`code-map.md`。
- `index.md` 只导航当前结果文档并说明各文档回答的唯一问题，不声明状态、日期、确认状态或运行证据。
- 正文元数据只声明 `设计状态` 与 `关联文档`；设计状态取 `Draft`、`Proposed`、`Accepted`、`Rejected`、`Superseded`、`Historical`。
- `关联文档` 只指向本项目或根仓库的稳定 `architecture/`、`design/`、`standards/` 文档，不关联代码、测试、ADR、plans、trackers 或 history。
- 正文与索引不得出现任务编号、具体日期、迁移进度、评审过程或现网读数；稳定项目名称、端口、表名和端点路径不属过程信息。
- 新增、重命名或删除 architecture 文件属于大修改，先登记 todo 与 plans 计划；文件移动与删除仍须逐次取得用户确认。

### 文档架构变更

未经 todo 任务与 plans 计划讨论确认，不得新增、删除或移动 `docs/` 目录或治理类目。获批后必须：

1. 更新 todo 的唯一任务行与承载计划；
2. 更新本节的文档分类表；
3. 更新 `docs/index.md` 的文档域导航；
4. 同步相关契约测试并保留迁移与回滚证据。

### 确认状态

- 受治理的 `design/`、`standards/` 正文文档声明 `确认状态：暂定 | 已确认`；`architecture/` 结果正文不使用确认状态。
- **已确认**是优先事实源；**暂定**可读可执行，但不得提升为已确认标准。
- 用户明确批准或适用任务完成且门禁通过后，才可将暂定转正并刷新最后更新；发现严重事实错误时由
  用户决定回退。
- 同一事实冲突时，运行代码与测试 > 已确认文档 > 暂定文档；同类固定文档按
  `architecture/` > `design/` > `plans/` 定位事实。无法自动裁决时询问用户，不以时间新旧绕过评审。

### 文档生命周期

```mermaid
flowchart LR
    A[todo 登记] --> B[plans 计划与评审]
    B --> C{用户确认?}
    C -- 否 --> B
    C -- 是 --> D[实现与验证]
    D --> E{交付类型}
    E -- 设计或架构 --> F[晋升 design 或 architecture]
    E -- 操作或实现 --> G[同步 guides 与 trackers]
    F --> H[按关闭规则收口]
    G --> H
```

- 新设计先在 `plans/` 承载；用户确认后以稳定名称晋升 `design/` 或并入 `architecture/`。
  晋升时设计状态为 `Accepted`、确认状态初始为 `暂定`，按转正条件变为已确认。
- 长期任务也使用各自长期计划；todo 的「承载」列始终直接指向唯一 `../plans/*.md`。
- 日期化进展、裁决与取证只写承载计划的「过程与证据」；todo 只保留冻结任务范围、成功标准和
  唯一指针。

### 代码与文档追溯

- [code-map.md](../architecture/code-map.md) 是代码、设计与测试映射的唯一事实源；模块文件头的
  DesignRef 只供反查，不是第二份映射表。
- 所有受管且非豁免模块必须在 code-map 恰好登记一次，声明层级职责、状态、设计关联与关联测试。
- 模块新增、移动、删除或改变职责时，同一变更内同步 code-map、文件头、关联设计与测试。
- 修改代码前先查 code-map；契约变化先完成设计或 ADR，再同步实现、映射与语义测试。

### 写作、命名与元数据

- 中文说明使用短句和明确主语；标识符、API 字段与外部协议保留英文。
- 活跃架构、设计、标准和指南使用稳定的小写英文连字符文件名，不绑定产品版本。
- 计划文件使用 `YYYY-MM-DD-<slug>.md`；`<slug>` 优先以关联 REQ ID 开头。
- 文档目录入口统一为小写 `index.md`；`docs/**/README.md` 禁止存在。
- 内部链接显式指向文件或 `index.md`；Mermaid 图与说明同正文维护，不提交派生图片。

| 体裁 | 元数据 |
| --- | --- |
| 架构结果类：`architecture/` 四篇正文 | `设计状态`、`关联文档`；不得声明实现状态、确认状态、最后更新或代码／测试／ADR 关联 |
| 契约正文类：`design/` 四篇 | `设计状态`、`确认状态`、`实现状态`、`最后更新`、`关联代码`、`关联测试`、`关联 ADR` |
| 目录索引类：各 `index.md` | `architecture/index.md` 纯导航；`design/index.md` 只声明 `状态` 与 `最后更新` |
| 标准 | `状态：Current`、`确认状态`、`最后更新`、`治理对象`、`依据`、`关联测试` |
| ADR | 按 [ADR 治理](adr-governance.md) |
| 指南与 tracker | 至少声明 `状态` 与 `最后更新` |

设计状态只允许 `Draft / Proposed / Accepted / Rejected / Superseded / Historical`；实现状态只允许
`Not Started / In Progress / Implemented / Verified / Blocked / Completed`。`Verified` 要求适用全量
门禁通过；`Blocked` 必须声明证据、恢复条件与责任位置。设计状态与确认状态正交。

### 固定文档骨架与可对账契约

骨架按体裁固定且穷举校验：

- `architecture/overview.md` 使用五节体：定位与边界 / 运行时结构 / 程序设计架构 /
  数据与资源边界 / 验证与维护。
- `architecture/api-contracts.md` 与 `architecture/code-map.md` 使用四段体：目的与边界 / 当前契约 /
  失败与兼容语义 / 验证与追溯。
- `architecture/database-design.md` 使用八章编号体，章名见其 H2；与根仓库总纲按章对读。
- `design/` 四篇使用六段体：目标与非目标 / 边界与事实源 / 核心设计 / 失败与质量语义 /
  验收判据 / 追溯；核心设计中的守则段统一名为「确定规范」。

固定文档的契约正文段不得出现任务编号（REQ/PLAN/ARCH/DEFECT）或具体日期。过程叙述只活在
plans 与 completed；末段追溯段允许 Accepted ADR、在地条文编号和归档来源链接，但不得把在地
条文指向已归档壳。

被守护解析的锚点标题不得随骨架改名：`### 端点总表`、`#### METHOD /path`、
`### <table> 列清单`。API 端点总表与 FastAPI 路由双向对账，列清单与 SQLAlchemy 列双向对账；
管理面端点单独成节，不进入公共总表。新增守护逐条做变异转红复验。

### 任务关闭

关闭顺序固定，缺任一项视为未收尾：

1. 将结论与逐项证据写入承载计划；
2. 按 todo 的成功标准逐条判定，压缩并从 todo 移除已关闭任务行；
3. 将关闭结果与证据原子迁入 completed 的六列历史账；
4. 在 `plans/index.md` 登记 Retain/Delete 去向；
5. 仅在阶段、主线或服务状态变化时刷新 project-status；
6. 运行定向契约测试、完整 pytest 与 ruff，并展示真实输出。

Retain 的计划归档到 `history/plans/`；Delete 的计划在事实已进入固定文档或 tracker、Git 锚点
有效后删除。两态均由用户确认，未指定时 agent 给出建议，不自行执行删除。

### 版本末期文档整理

每次版本确认前执行一轮：合并已接受的 ADR 决定、同步固定文档、梳理 design 三态、迁移已完成
任务、处置长期任务、核对确认状态与元数据、复扫链接和契约对账、评估文档结构与指南命令。
执行记录写入该轮承载计划；本轮不自动把 project-status 写成历史日志。

## 执行与门禁

- 文档入口、元数据、链接、代码引用、标准集合、计划与 tracker 治理由 `tests/contract/` 守护。
- 改动活跃架构、设计、ADR、标准或 tracker 后，运行对应契约测试及完整门禁
  （`pytest tests -q` + `ruff check src tests`）。
- 涉及根仓库边界时先确认[跨项目协作流程](cross-project-collaboration.md)，不越权写入。

## 变更与取代

改变文档分类、事实归属、确认状态、强制元数据、固定骨架、关闭顺序或归档条件时，必须先新增
ADR。措辞、勘误、链接和不改变语义的整理可直接修改。活跃标准不保留版本副本；旧内容从 Git
恢复或按归档规则进入 `history/`。
