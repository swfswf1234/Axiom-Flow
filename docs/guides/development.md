# 开发指南

状态：Current
最后更新：2026-11-28

## 目的与边界

本指南是 Axiom-Flow 的开发流程、任务分级、计划准入与本地门禁入口。任务台账字段以
[todo.md](../trackers/todo.md) 为准，文档关闭与归档以
[文档治理规范](../standards/doc-governance.md) 为准；本页不复制二者的规则正文。

## 环境与配置

| 项 | 值 |
| --- | --- |
| Python | 3.12（Anaconda 环境 `QED_env`：`D:\software\anaconda3\envs\QED_env\python.exe`） |
| 包管理 | `pip install -e ".[dev]"`（`pyproject.toml` 为依赖事实源） |
| 推理服务 | WSL Ubuntu 24.04 + Docker Compose（见[运维指南](operations.md)） |
| 机器绑定事实 | UUID、绝对路径、端口与 `.env` 有效值见[本地开发环境](local-dev.md) |

| 变量 | 说明 | 默认值 |
| --- | --- | --- |
| `AXIOM_PORT` | 本服务监听端口 | `8902` |
| `QED_DATA_ROOT` | 数据根：产物落 `parsed/`，源 PDF 读 `raw/` | **必填**，无默认（[ADR 0009](../adr/0009-data-root-must-be-explicit.md)） |
| `QED_DB_*` | MySQL 连接；本机默认库与测试库见 local-dev | — |
| `AXIOM_OCR_ENGINE` | 解析引擎：`mineru`（先落地）/ `paddleocr-vl` / `qwen-vl`（预留） | `mineru` |
| `QED_OCR_MODEL_URL` | 图像槽位本地端点（MinerU 容器，`/health`） | `http://127.0.0.1:5002` |
| `AXIOM_OCR_TIMEOUT` | 单块一次解析调用的超时秒数，每块独立计 | `600` |
| `AXIOM_PARSE_WINDOW_SIZE` | 全本解析每块页数，串行提交 | `56` |
| `API_KEY` / `AXIOM_VISION_MODEL` | 仅 qwen-vl 云端档位预留（`.env` 注释态） | — |

模型生命周期与调参归 QED-Engine（8900）；本服务经引擎适配器直连模型服务，配置与协议见
[模型与引擎对接](../design/model-integration.md)。服务支持独立部署；由 QED-Engine 启动时可经
向上走查跟随根 `.env`，两边配置允许不一致。

## 常用命令与门禁

```powershell
# 安装
& D:\software\anaconda3\envs\QED_env\python.exe -m pip install -e ".[dev]"

# 默认完整门禁
$env:PYTHONUTF8 = "1"
& D:\software\anaconda3\envs\QED_env\python.exe -m pytest tests -q
& D:\software\anaconda3\envs\QED_env\python.exe -m ruff check src tests

# 真机冒烟（需 MinerU 5002 在线；默认 skip，须显式开启）
$env:QED_SMOKE_LIVE = "1"
& D:\software\anaconda3\envs\QED_env\python.exe -m pytest tests/smoke -q -m smoke

# MySQL 提交边界集成测试（需本机 mysqld 在线；默认 skip，须显式开启）
$env:QED_TEST_MYSQL = "1"
& D:\software\anaconda3\envs\QED_env\python.exe -m pytest tests/integration -q
```

默认门禁不访问公网、不要求 API key、不调用外部模型、不写运行数据库。真机冒烟只用临时目录中的
合成 PDF 与 SQLite，不读写真实 `QED_DATA_ROOT` 或共享 `qed` 库；显式开启后模型不可达即失败。
`QED_TEST_MYSQL=1` 只连回环 MySQL 的 `qed_test`，只操作本方 `af_*` 表族与 `alembic_version`，
夹具删除表前逐名断言，绝不删除数据库。测试分层与隔离判据以
[测试架构与门禁](../standards/testing.md) 为准。

缓存与临时文件落点见[临时目录与数据存储规范](../standards/storage-conventions.md)。DSH Low
完整性 shell 无法写入既有 Medium 目录时，使用 local-dev 登记的缓存规避方式，不改写仓库权限。
`.githooks/pre-push` 是生效中的凭证防泄漏钩子，保留不动。

## 任务分类与准入

任务工作类型 A/B/C/D 与 `AGENTS.md` 的变更对象分级正交，两者都须判定。无法判定时不实施，
由用户裁决。

| 类型 | 适用 | 准入要求 |
| --- | --- | --- |
| A 类 | 日常小规模源码、文档或数据操作 | 不新增 todo 任务或独立计划，以差异与验证记录承接；不得借此拆分大修改 |
| B 类 | 新功能、重构、多步变更 | 登记 todo，建立唯一计划，验收后关闭 |
| C 类 | 外部依赖、供应商选型、模型或工具实验 | 登记 todo 与计划；先冻结假设、样本、内容哈希、预算和采纳门槛，结果经 ADR 接受后才成为设计 |
| D 类 | 正式发布、受保护环境、大规模数据操作 | 登记 todo 与计划；备份、回滚、完整差异复核缺一不可，不得隐式执行 |

长期任务同样建立各自长期计划，由 todo 的「任务描述」列主计划链接唯一指向。破坏性重构允许，但须先保留
回滚点并小步推进。用户是唯一决策者，不设委员会式评审。

## 计划契约

1. **命名**：活跃计划使用 `docs/plans/YYYY-MM-DD-<slug>.md`，`index.md` 只作导航。
2. **元数据**：恰好声明 `状态`、`任务类型`、`最后更新`、`关联 ADR`、`关联设计`、
   `关联 Tracker`、`归档判定` 七个字段。计划状态只取 `Accepted / In Progress / Blocked`；
   `Accepted` 表示方案已获确认但尚未开始执行。
3. **章节**：依次包含 `目标与成功标准`、`范围与非目标`、`前置条件`、`工作项`、
   `验证与验收`、`回滚`、`关闭与归档`，并用 `过程与证据` 承载日期化进展、裁决和取证。
   `Blocked` 计划另含 `阻塞与恢复`，写明阻塞证据、恢复条件、责任位置与复核触发点。
4. **唯一承载**：一枚活跃任务在「任务描述」列以一个主计划链接指向计划；一个活跃计划只由一枚
   任务行链接承载。计划的 `关联 Tracker` 写明对应 REQ ID。任务范围、状态与冻结成功标准在 todo 维护，
   中间过程与进度整理在计划壳，计划不复制冻结判据正文。todo 固定七列（含「父任务」列），普通子任务填
   唯一父任务，跨项目请求承接行、修复台账、核心与长期任务填 `—`。
5. **状态分离与映射**：todo 任务状态统一中文四态 `待开始 / 进行中 / 待验收 / Blocked`；计划状态仍取
   英文 `Accepted / In Progress / Blocked`。映射为：计划获确认未启动时 `Accepted ↔ 待开始`；执行中
   `In Progress ↔ 进行中`；实现与门禁完成待人工验收时 `In Progress ↔ 待验收`；`Blocked ↔ Blocked`。
6. **并发**：普通任务轮同时 `进行中` 的普通/修复任务不超过 8 枚，`待验收` 不占执行槽；核心与长期任务
   不计。超额时先收口、改判，用户可显式豁免。进场先声明操作行并检查上限。
7. **关闭**：判定、todo 到 completed 的迁移、Retain/Delete 与索引登记按
   [文档治理规范](../standards/doc-governance.md) 执行；本指南不另立关闭口径。

计划与 todo 变更后运行 `tests/contract/test_plan_governance.py` 与
`tests/contract/test_tracker_governance.py`。

## 六步开发流程

1. **进场读必读**：读 `AGENTS.md`、[项目状态](../trackers/project-status.md)、local-dev、
   [代码规范](../standards/code-standards.md)、[存储规范](../standards/storage-conventions.md)；
   涉及模块再读对应 architecture、design 与 [code-map](../architecture/code-map.md)。
2. **定级**：按 `AGENTS.md` 的变更边界与本章 A/B/C/D 分类判定，未定级不实施。
3. **立项**：按准入要求登记唯一 todo 行与承载计划；设计小修走设计修复台账，豁免级直接实施。
4. **实现**：用 code-map 定位模块，先写失败测试再写最小实现；同步文件头、DesignRef、映射与测试。
5. **验证**：运行适用定向测试及完整门禁，展示真实输出后才可声称完成。
6. **收尾**：按文档治理完成结论、台账迁移、归档登记与现状刷新，再确认全量门禁。

## 标准映射与技能

技能与工具层为双端并存，各自演化、不互为镜像：

- **Qoder 端**：本仓 L2 治理技能正本在 `.qoder/skills/`，全局 L1 通用技能在机器级
  `~/.qoder/skills/`；版本控制取 `.qoder/*` ＋ `!.qoder/skills/` ＋ `!.qoder/settings.json`。
- **DSH 端**：本仓正本在 `.dsh/skills/`，扫描与机器绑定事实见 local-dev；版本控制取
  `.dsh/*` ＋ `!.dsh/skills/`。

两端技能只引用「概念」，不硬编码单一 agent 端专有工具；实际路径由 `AGENTS.md` 的
「标准映射」表定位。受控差异只允许作用域、编号与本机实测事实三类，H2 骨架与状态枚举不动。
新增或改名标准后，同步更新 `AGENTS.md`、`docs/standards/index.md` 与相关技能指针。
