---
description: P5 方案草案入口 — 能力地图定责、域包定边界、Reviewer 反查
argument-hint: 需求或问题文本
allowed-tools: ["Read", "Grep", "Bash"]
---

# /design — P5 新库方案草案入口

> 当前按 P5 新库执行：只在需求需要底层能力或跨系统职责时输出方案草案；用能力地图定位职责，用域包和 system facts 校验边界。`legacy/` 只作历史归档，不得作为新结论来源。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取 PM 入口原则；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`。
4. `capability-map/capability-index.yaml` 和 `capability-map/repo-domain-registry.yaml`。
5. 命中的 `product-prd-framework/03_domain_packs/<域>/01_scope_and_boundary.md`、`product-prd-framework/03_domain_packs/<域>/04_process_and_flows.md`、`product-prd-framework/03_domain_packs/<域>/05_decision_trees.md`、`product-prd-framework/03_domain_packs/<域>/10_system_fact_links.md`。
6. 相关 `applications/<仓>/system_facts/`。

## 域包路由

- finance：资产账务、余额流水、发扣回滚、营销豆。
- jobs：任务、过期、补偿、迁移回刷。
- budget：预算额度与占用释放。
- mall：兑换、商品、库存、履约消费。
- board：看板报表和展示数据链路。
- sep：商业化积分/SEP 下游消费方。
- shoppingbeans：购物返豆、返豆黑名单和台账。

## L0 索引检索（规则级精确获取）

回答/分析涉及具体业务规则时，先查 L0 索引再读原文，不整文件加载：

```bash
bash hooks/query-cards.sh <业务关键词>              # 语义通道：多词 AND
bash hooks/query-cards.sh --anchor <代码符号>          # 精准通道：反查规则卡
bash hooks/query-cards.sh --repo <仓> <关键词>        # 路由命中仓后收窄
```

输出 `path<TAB>line<TAB>end_line<TAB>id<TAB>title`，按 `Read(path, offset=line, limit=end_line-line+1)` 精确读。索引 miss 再 Grep system_facts 兜底。

## 能力地图使用

- `/design` 默认必须走 `capability-map/capability-index.yaml`；如果不涉及底层能力，先说明“不需要 design”。
- 方案草案只输出业务职责、影响范围、风险和待产研讨论点，不替代研发设计。
- 能力地图缺边时，只能回查 `applications/<仓>/system_facts/` 或当前源码；仍无证据则标“需补证据”。

## Reviewer 使用

- 使用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 检查来源、边界和业务语言。
- 使用命中域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md` 反查资损、逆向、任务、展示等遗漏。
- finance 主域追加 `product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`；输出前可用 `product-prd-framework/07_reviewers/output_compressor.md` 压缩为评审摘要。

## 输出规则

- 禁止输出类名、接口名、表名、状态码到 PM 正文；技术证据只作为内部锚点。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
