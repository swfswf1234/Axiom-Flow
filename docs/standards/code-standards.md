# 代码规范

状态：Current
确认状态：已确认
最后更新：2026-11-28
治理对象：Axiom-Flow 代码风格、模块追溯、分层边界、错误与日志、依赖声明及实现同步
依据：[ADR 0022](../adr/0022-governance-standards-and-trackers-convergence.md) 与本仓库既有实现约束
关联测试：`tests/contract/test_code_document_mapping.py`、`tests/contract/test_fixed_document_form.py`、`tests/contract/test_test_suite_governance.py`

## 目的与边界

本标准只约束 Axiom-Flow 仓库。代码、设计与测试映射的唯一事实源是 [code-map](../architecture/code-map.md)；测试分层与隔离归[测试架构与门禁](testing.md)，临时目录与数据落位归[临时目录与数据存储规范](storage-conventions.md)，可复制命令归[开发指南](../guides/development.md)。本标准不复制上述正文。

## 强制规则

### 通用与模块追溯

- 中文交流与必要注释；标识符、API 字段和外部协议名保留英文，文件使用 UTF-8 与 LF。
- Python 模块、函数与变量使用 `snake_case`，类使用 `PascalCase`，常量使用 `UPPER_SNAKE`，内部符号以 `_` 开头。
- 所有受管且非豁免模块（`__init__.py`、`__main__.py` 与无业务语义的极短文件豁免）必须在 code-map 恰好登记一次，声明层级职责、状态、设计关联与关联测试。
- 新增、移动、删除模块或改变职责时，同一变更内同步 code-map、关联设计和测试；修改前先搜索旧路径，确认无残余引用。
- 受管 Python 模块文件头声明 `设计关联（DesignRef）`，只用于反查，不形成第二份映射表。

### Python 与静态检查

- 语言基线为 `pyproject.toml` 的 `requires-python = ">=3.12"`。
- Ruff 配置以 `pyproject.toml` 为准：`target-version = "py312"`、`line-length = 120`、`lint.select = ["E", "F", "I", "B", "UP"]`、`ignore = ["E501"]`。
- 公开函数与路由使用类型标注；外部请求经 Pydantic 模型校验，领域输入在服务边界校验。
- 不吞异常；领域错误经既有异常映射为稳定 HTTP 状态与错误码，错误信息不得包含密钥或完整敏感载荷。
- 日志包含可定位的模块与关键参数，不打印密钥、完整模型载荷或用户数据正文。

### 分层与业务边界

- API 路由负责参数校验、任务编排和错误映射；解析、梳理、文件与数据库逻辑经编排层、适配层或仓储层执行。
- 引擎适配器只负责模型协议、显式分派与结果归一化边界；文件写入、重试、校验、哈希与去重由通用编排或持久化服务承担。
- 模型输出不直接成为资源事实；结构化结果按既有契约校验，人工确认与版本作用域不得被绕过。
- 模型生命周期、模型文件、启停、探针与调参归 8900；Axiom-Flow 只消费模型服务契约。
- 共享表按跨项目契约读写；`qed_llm_calls` 生产记账边界见 [ADR 0020](../adr/0020-shared-table-write-and-llm-accounting-boundary.md)。
- 密钥只存 `.env`，不下发、不进入日志、异常或响应；TLS 校验默认开启，仅用户显式配置可关闭。

### 依赖与公开契约

- 后端依赖唯一事实源为 `pyproject.toml`，不隐式 import 未声明包；构建后端与包数据配置随该文件维护。
- 修改公开 CLI、配置、目录 schema、资源 schema 或 API 契约时，同一变更内同步当前设计、指南与测试。
- 变更超出已确认设计或承载计划范围时，先回文档面补设计并取得裁决，不顺手扩展实现。

## 执行与门禁

- 修改前在 code-map 定位职责、设计关联与定向测试；契约变化先完成适用 ADR 或设计，再同步实现与映射。
- 模块映射由 `tests/contract/test_code_document_mapping.py` 与 `tests/contract/test_fixed_document_form.py` 守护；测试分层由 `tests/contract/test_test_suite_governance.py` 守护。
- 完整测试、Ruff、CLI 与 catalog 冒烟命令见[开发指南](../guides/development.md)，全部通过方可声称完成。

## 变更与取代

改变语言基线、静态检查配置、分层边界、允许与禁止清单、code-map 事实源地位或受管范围时，先按 [ADR 治理规范](adr-governance.md) 新增 ADR。模块清单、DesignRef、措辞与链接的普通同步可直接修改。
