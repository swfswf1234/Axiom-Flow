# 临时目录与数据存储规范

状态：Current
确认状态：已确认
最后更新：2026-11-28
治理对象：Axiom-Flow 运行产物、开发临时文件、共享数据根边界、缓存与测试隔离
依据：[ADR 0022](../adr/0022-governance-standards-and-trackers-convergence.md)、[ADR 0009](../adr/0009-data-root-must-be-explicit.md)
关联测试：`tests/contract/test_storage_conventions_governance.py`、`tests/unit/test_service_scripts.py`

## 目的与边界

本标准只规定 Axiom-Flow 如何写入共享数据根和本仓库临时面。共享数据根的目录契约归根仓库 `docs/design/dataset-conventions.md`，配置变量归[模型与引擎对接](../design/model-integration.md)与根仓库统一配置，表结构归[数据库实现与迁移说明](../architecture/database-design.md)。本标准只链接这些正本，不复制跨项目正文。

## 强制规则

### 数据根与产物

- 数据文件经 `QED_DATA_ROOT` 指向共享数据根，不进入版本控制；数据根必须显式配置，缺失或指向仓内退役目录时启动失败。
- 源 PDF 从 `raw/` 读取，解析产物只写 `parsed/`；`raw/` 文件不可变，改名、删除或替换前需登记并同步数据库内容身份。
- 不隐式扫描、移动或删除用户数据根内的 PDF；真实数据操作需人工窗口与明确范围。
- 版本目录、页图、清单与内容寻址文件按当前解析设计落盘；仓库根 `data/` 已退役，永久不是数据根。
- 根 `tmp/` 与 `<QED_DATA_ROOT>/tmp/` 是两个位置；服务永不写入数据根临时桶。

### 仓库运行产物

| 产物类别 | 唯一落位 | 约束 |
| --- | --- | --- |
| 服务运行产物（pid、mode、stderr、应用日志） | 仓库 `logs/` | 只收本项目运行面，文件数 ≤3，不写外部组件日志 |
| 开发临时文件（探针、捕获输出、一次性编辑脚本、窗口驱动） | 仓库 `tmp/` | 已忽略且不进入门禁收集面；用完清理，不充当长期证据库 |
| 重要过程数据（真实模型试运行、回填举证、D 类备份） | 仓库 `tmp/` 分桶 | 按任务或用途分桶；采纳内容按既有原子落盘契约进入 `parsed/` |
| pytest / Ruff 缓存 | 仓库 `tmp/` | 不在仓库根留 `.pytest_cache/` 或 `.ruff_cache/` |

- 证据结论与索引写入对应 `docs/plans/` 承载壳；`tmp/` 不替代计划、台账或审计。
- `scripts/` 只放长期受管脚本；仓库根、源码目录与文档目录不得散落运行日志、pid 或一次性快照。
- 历史文档与已关闭基线保留当时落位记载；活跃文档和计划按本标准书写，不批量改写历史正文。

### 测试隔离

- 自动测试只使用临时目录，不读取或修改真实数据根，不写运行数据库。
- 默认测试不访问公网、不要求 API key、不调用外部模型；真实连通性由人工显式开启并记录。
- MySQL 冒烟默认 skip，仅人工显式触发且只允许测试库；边界见[测试架构与门禁](testing.md)与 [ADR 0005](../adr/0005-mysql-integration-test-isolation.md)。

## 执行与门禁

- 数据布局、资源岛退役与 staging 行为由 `tests/contract/test_storage_conventions_governance.py` 守护；服务日志与 pid 落位由 `tests/unit/test_service_scripts.py` 守护。
- 目录或落位语义变化先按 [ADR 治理规范](adr-governance.md) 立 ADR，再同步实现、设计与测试。
- 完整门禁命令见[开发指南](../guides/development.md)。

## 变更与取代

改变运行产物落点、临时区职责、数据根写入语义或测试隔离时，先新增 ADR。措辞、链接和不改变语义的整理可直接修改；历史落位依据由 Git 与归档 ADR 追溯。
