---
description: P5 业务问答入口 — 路由 7 域知识包、能力地图与 Reviewer
argument-hint: 需求或问题文本
allowed-tools: ["Read", "Grep", "Bash"]
---

# /ask — P5 新库业务问答入口

> 当前按 P5 新库执行：7 个业务域知识包齐备，`capability-map/capability-index.yaml` 状态为 `P4_ready`，Reviewer 层可用于回答前自检。`legacy/` 只作历史归档，不得作为新结论来源。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段、已完成域和仍阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取 PM 入口原则、输出标注和禁用事项；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`：先判主域、辅助域和候选仓库。
4. `capability-map/capability-index.yaml`：涉及能力归属、调用链、影响面、跨域关系时必须路由。
5. 命中的 `product-prd-framework/03_domain_packs/<域>/README.md`、`product-prd-framework/03_domain_packs/<域>/01_scope_and_boundary.md`、`product-prd-framework/03_domain_packs/<域>/02_terms_and_concepts.md`、`product-prd-framework/03_domain_packs/<域>/10_system_fact_links.md`。

## 域包路由

- 京豆核心资产、余额、流水、扣减、营销豆：读 `product-prd-framework/03_domain_packs/finance/`。
- 定时任务、过期扣减、预警、迁移、回刷：读 `product-prd-framework/03_domain_packs/jobs/`。
- 预算、额度、预算账户：读 `product-prd-framework/03_domain_packs/budget/`。
- 积分商城、兑换、商品、履约消费：读 `product-prd-framework/03_domain_packs/mall/`。
- 数据看板、报表、展示口径：读 `product-prd-framework/03_domain_packs/board/`。
- 商业化积分、SEP 下游消费方：读 `product-prd-framework/03_domain_packs/sep/`。
- 购物返豆、返豆黑名单、Plus/大盘返豆、订单返豆台账：读 `product-prd-framework/03_domain_packs/shoppingbeans/`。

## L0 索引检索（规则级精确获取）

回答/分析涉及具体业务规则时，先查 L0 索引再读原文，不整文件加载：

```bash
bash hooks/query-cards.sh <业务关键词>              # 语义通道：多词 AND
bash hooks/query-cards.sh --anchor <代码符号>          # 精准通道：反查规则卡
bash hooks/query-cards.sh --repo <仓> <关键词>        # 路由命中仓后收窄
```

输出 `path<TAB>line<TAB>end_line<TAB>id<TAB>title`，按 `Read(path, offset=line, limit=end_line-line+1)` 精确读。索引 miss 再 Grep system_facts 兜底。

## 能力地图使用

- 问“谁负责、改哪里、影响哪些系统、链路怎么走”时，必须查 `capability-map/capability-index.yaml`。
- 命中多个域时，先用 `route_indexes.by_business_action` 找能力，再回到对应域包和 `applications/<仓>/system_facts/` 查事实。
- 命中 `asset` 或 `asset-shop` 相关能力时，直接标 `BLOCKED`，不得用历史材料补结论。

## Reviewer 使用

- 回答前用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 做来源、边界、业务语言自检。
- 主域为 finance 时追加 `product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`；其他域使用命中域包的 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md`。
- 复杂答案可用 `product-prd-framework/07_reviewers/output_compressor.md` 压缩为 PM 可读版。

## 输出规则

- 先给结论，再列依据和缺口。
- 来源只用新库域包、能力地图、`applications/<仓>/system_facts/`、当前源码或 PM 已确认材料。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
