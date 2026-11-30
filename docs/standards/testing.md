# 测试架构与门禁

状态：Current
确认状态：已确认
最后更新：2026-11-28
治理对象：测试分层、默认隔离、显式真机层、测试编写约定与本地门禁
依据：治理收敛决定（[ADR 0022](../adr/0022-governance-standards-and-trackers-convergence.md)）
关联测试：`tests/contract/test_test_suite_governance.py`

## 目的与边界

本项目采用分层但轻量的测试策略：单元测试覆盖纯逻辑，集成测试用 mock 覆盖外部服务，冒烟测试
在显式开启时验证本机真实链路。无远端 CI，本地门禁是唯一门禁。

## 强制规则

### 测试分层

| 层 | 目录 | 内容 | 执行 |
| --- | --- | --- | --- |
| 单元 | `tests/unit/` | schemas 校验、质量信号、状态机、哈希与文件名 | 门禁必跑 |
| 集成 | `tests/integration/` | 编排层对外部服务的 mock 调用；真 MySQL 提交边界用例需 `QED_TEST_MYSQL=1` | mock 面门禁必跑；MySQL 面显式执行 |
| 冒烟 | `tests/smoke/` | 本机真实模型链路的小样验证 | `QED_SMOKE_LIVE=1` 显式执行，默认 skip |
| 契约 | `tests/contract/` | 文档、标准、ADR、代码映射与接口契约守护 | 门禁必跑 |

### 默认隔离

- 默认测试不访问公网、不要求 API key、不调用外部模型、不写运行数据库；TLS 校验默认开启。
- 测试数据只使用 `tmp_path` 或临时库，不读写真实 `QED_DATA_ROOT`、不隐式扫描或移动真实 PDF。
- `QED_TEST_MYSQL=1` 只连本机回环 MySQL 的 `qed_test`，只操作本仓库自有的 `af_*` 表族与
  `alembic_version`；夹具删除前逐名断言并校验 `SELECT DATABASE()`，绝不删除数据库。
- `QED_SMOKE_LIVE=1` 只连本机回环模型服务，使用合成 PDF 与 SQLite；显式开启后模型不可达即失败，
  不静默跳过。真实数据根与共享业务库仍禁止写入。

### 本地门禁

```powershell
& D:\software\anaconda3\envs\QED_env\python.exe -m pytest tests -q
& D:\software\anaconda3\envs\QED_env\python.exe -m ruff check src tests
```

- 推送 `develop` 或合并回 `main` 前必须完成本地门禁；分支已推送不等于已验证。
- 不新增 GitHub Actions 等远端 CI 配置。命令与机器事实见
  [开发指南](../guides/development.md)与[本地开发环境](../guides/local-dev.md)。

### 测试编写

- 测试与被测代码按模块对应命名 `test_<模块>.py`；契约或行为变化先写失败测试，再写最小实现。
- 冒烟测试可单独运行，外部依赖的健康检查先于真实调用。
- 文档体系变化同步契约测试；新守护逐条做变异转红复验，不把历史字符串、commit 锚点或具体用例名
  写进结构断言。

## 执行与门禁

- 测试分层或门禁配置变化后运行 `tests/contract/test_test_suite_governance.py`，再运行全量门禁。
- 契约守护面变化时同步 code-map 与相关设计文档。

## 变更与取代

改变测试分层、门禁组成或隔离边界时必须先新增 ADR。措辞、链接和不改变语义的整理可直接修改。
