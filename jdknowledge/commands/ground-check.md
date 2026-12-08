---
description: P5 接地检查入口 — 校验产物是否读到新库和真实证据
argument-hint: PRD、回答或命令产物路径
allowed-tools: ["Read", "Grep", "Bash"]
---

# /ground-check — P5 新库接地检查入口

> 当前按 P5 新库执行：检查产物是否正确使用 7 域知识包、能力地图、system facts 和 Reviewer，重点识别假来源、越界和阻塞项被粉饰。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/evidence_and_confidence_rules.md`。
3. `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`。
4. `capability-map/capability-index.yaml`。
5. `product-prd-framework/07_reviewers/common_prd_reviewer.md`、`product-prd-framework/07_reviewers/domain_reviewer_contract.md`、`product-prd-framework/07_reviewers/output_compressor.md`。
6. 产物命中的 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md` 和 `product-prd-framework/03_domain_packs/<域>/10_system_fact_links.md`。

## 域包路由

- 先从产物主题反推主域和辅助域，再读对应域包。
- finance、jobs、budget、mall、board、sep、shoppingbeans 七域以 `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md` 为路由入口。
- 如果产物涉及 `asset` 或 `asset-shop` 却没有 `BLOCKED`，直接列为严重问题。

## 能力地图使用

- 必须核对产物中的能力、系统、链路和影响范围是否能在 `capability-map/capability-index.yaml` 找到依据。
- 能力地图没有证据而产物写成已确认，判为接地失败。
- 能力地图有 `blocked_dependencies` 的，检查产物是否保留阻塞说明。

## Reviewer 使用

- 必须使用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 做通用接地检查。
- 必须使用命中域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md`；finance 主域追加 `product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`。
- 输出问题可按 `product-prd-framework/07_reviewers/output_compressor.md` 压缩为“阻塞/重要/建议”。

## 输出规则

- 输出接地结论、命中域包、能力地图证据、问题清单、修正建议和是否可继续。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
