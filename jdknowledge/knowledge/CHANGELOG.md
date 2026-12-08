# Changelog

本项目遵循 Keep a Changelog 分类，使用 `Unreleased` 接收未发布变更。

## Unreleased

### Added

- 按《知识卡片知识库通用方案 v2.0》从旧索引迁移 1096 张卡；保留旧 ID、原文行区间、来源与代码符号。
- 新增类型/场景注册表、机器索引、槽位反查、append-only 使用日志及读写校验工具。
- 所有迁移卡均为 tentative；自动迁移不代表人工确认，last_verified_basis 标明日期来源。

### Changed

- 2026-12-08 同步 7 个已登记代码仓；新增 48 条规则及 17 个新节卡，更新 7 条既有规则。
- 新增规则对应 v2 卡：`MALL-RULE-042`, `MALL-RULE-038`, `MALL-RULE-052`, `MALL-RULE-039`, `MALL-RULE-040`, `MALL-RULE-041`, `MALL-RULE-048`, `MALL-RULE-053`, `SEP-RULE-058`, `SEP-RULE-072`, `SEP-RULE-062`, `SEP-RULE-059`, `SEP-RULE-060`, `SEP-RULE-061`, `FINANCE-RULE-067`, `FINANCE-RULE-068`, `FINANCE-RULE-069`, `FINANCE-RULE-055`, `FINANCE-RULE-056`, `BUDGET-RULE-022`, `FINANCE-RULE-172`, `FINANCE-RULE-212`, `FINANCE-RULE-213`, `FINANCE-RULE-214`, `FINANCE-RULE-215`, `FINANCE-RULE-216`, `FINANCE-RULE-217`, `FINANCE-RULE-218`, `FINANCE-RULE-230`, `FINANCE-RULE-235`, `FINANCE-RULE-236`, `FINANCE-RULE-219`, `FINANCE-RULE-220`, `FINANCE-RULE-221`, `FINANCE-RULE-222`, `FINANCE-RULE-223`, `FINANCE-RULE-224`, `FINANCE-RULE-225`, `JOBS-RULE-094`, `JOBS-RULE-095`, `JOBS-RULE-096`, `JOBS-RULE-097`, `JOBS-RULE-098`, `JOBS-RULE-099`, `JOBS-RULE-087`, `JOBS-RULE-100`, `JOBS-RULE-101`, `JOBS-RULE-102`。
- 更新规则对应 v2 卡：`MALL-RULE-020`, `MALL-RULE-023`, `SEP-RULE-044`, `SEP-RULE-046`, `FINANCE-RULE-186`, `JOBS-RULE-084`, `JOBS-RULE-103`。

### Added

- 2026-12-08 补齐旧索引未覆盖的源码事实/能力/待裁决卡：`JDK-INT-001`(p2-fin-point-mall-002), `JDK-INT-002`(p2-jd-sep-001), `JDK-INT-003`(p2-newadmin-jpos-002), `JDK-INT-004`(p2-newsoa-jpos-002), `JDK-INT-005`(p2-newadmin-jpos-003), `JDK-INT-006`(p2-newadmin-jpos-004), `JDK-INT-007`(p2-newsoa-jpos-004), `JDK-INT-008`(p2-newadmin-jpos-005), `JDK-OQ-001`(C-001), `JDK-OQ-002`(C-002), `JDK-OQ-003`(C-003), `JDK-OQ-004`(C-004), `JDK-OQ-005`(C-005), `JDK-OQ-006`(C-006), `JDK-OQ-007`(C-007), `JDK-OQ-008`(C-008), `JDK-OQ-009`(C-009), `JDK-OQ-010`(C-010)。
