# 规范索引

状态：Current
最后更新：2026-11-28

本目录保存 Axiom-Flow 的六份工程治理标准。[AGENTS.md](../../AGENTS.md) 负责按任务路由，
本索引只登记唯一入口；v1 规范留在 `docs/history/v1-20260814/standards/`。

| 标准 | 治理对象 | 关联测试 |
| --- | --- | --- |
| [文档治理规范](doc-governance.md) | 文档分类、事实边界、确认状态、体裁、追溯、关闭与归档 | `test_document_structure.py`、`test_fixed_document_form.py`、`test_markdown_links.py`、`test_code_document_mapping.py` |
| [ADR 治理](adr-governance.md) | ADR 准入、编号、结构、状态、承接与归档 | `test_adr_governance.py` |
| [代码规范](code-standards.md) | 模块分层、DesignRef、类型、错误、日志、安全与依赖边界 | `test_code_document_mapping.py` |
| [临时目录与数据存储规范](storage-conventions.md) | 数据根、原始文件、产物、临时目录、缓存与日志落点 | `test_storage_conventions_governance.py` |
| [测试架构与门禁](testing.md) | 测试分层、默认隔离、显式真机层与本地门禁 | `test_test_suite_governance.py` |
| [跨项目协作流程](cross-project-collaboration.md) | 独立工作区、请求接收/发起、回执与误写处置 | `test_standard_governance.py` |
