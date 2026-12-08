# Changelog

本项目遵循 Keep a Changelog 分类，使用 `Unreleased` 接收未发布变更。

## Unreleased

### Added

- 按《知识卡片知识库通用方案 v2.0》从旧索引迁移 298 张卡；保留旧 ID、原文行区间、来源与代码符号。
- 新增类型/场景注册表、机器索引、槽位反查、append-only 使用日志及读写校验工具。
- 所有迁移卡均为 tentative；自动迁移不代表人工确认，last_verified_basis 标明日期来源。

### Changed

- 2026-12-08 按 virtual-card-sdk@872c5a57a6a1 更新 F01-F16 对应的 Core 来源卡；修正 C01-C06，3 张判断卡保留复核标记。
- 新增横切节卡：`GLOBAL-RULE-010`。其余变更按卡片 source_refs 与候选报告 F01-F16 对账。
