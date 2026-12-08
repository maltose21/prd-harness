---
description: P5 需求提取入口 — 使用 7 域知识包、能力地图和 Reviewer 抽取需求点
argument-hint: 需求或问题文本
allowed-tools: ["Read", "Grep", "Bash"]
---

# /extract — P5 新库需求提取入口

> 当前按 P5 新库执行：先提纯输入，再路由 7 域知识包，必要时走能力地图确认影响面，最后用 Reviewer 反查遗漏。`legacy/` 只作历史归档，不得作为新结论来源。

## 调用 skill（先于一切文档阅读）

1. 调用 `jdbean-extract-pipeline` skill（`skills/jdbean-extract-pipeline/`），把需求材料传入，由 skill 指引提取流程；禁止跳过 skill 直接按本文档手写。
2. 提取前调用 `jdbean-knowledge-loader` skill（`skills/jdbean-knowledge-loader/`）加载知识上下文（总账、能力地图、域知识包、system_facts）。

## 必读

1. `docs/PROGRESS.md`：确认 7 域齐备和 `asset`、`asset-shop` 阻塞状态。
2. `product-prd-framework/PM_AGENT.md`：读取 PM 入口原则、来源标注和禁用事项；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/01_input_intake/brd_clarification_checklist.md`：提纯输入、识别事实/冲突/缺口。
4. `product-prd-framework/02_requirement_taxonomy/requirement_types.md` 和 `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`：判断需求类型和主辅域。
5. `capability-map/capability-index.yaml`：提取影响范围和系统职责时必须使用。
6. 命中的 `product-prd-framework/03_domain_packs/<域>/` 目录。

## 域包路由

- finance：京豆核心资产、余额、流水、发放、扣减、营销豆。
- jobs：过期、定时任务、批处理、预警、迁移、回刷。
- budget：预算、额度、预算账户、预算占用与释放。
- mall：积分商城兑换、商品、库存、订单履约消费。
- board：数据看板、统计报表、前端展示口径。
- sep：商业化积分、SEP 下游消费方、渠道积分。
- shoppingbeans：购物返豆、返豆黑名单、Plus/大盘返豆、订单返豆台账。

## L0 索引检索（规则级精确获取）

回答/分析涉及具体业务规则时，先查 L0 索引再读原文，不整文件加载：

```bash
bash hooks/query-cards.sh <业务关键词>              # 语义通道：多词 AND
bash hooks/query-cards.sh --anchor <代码符号>          # 精准通道：反查规则卡
bash hooks/query-cards.sh --repo <仓> <关键词>        # 路由命中仓后收窄
```

输出 `path<TAB>line<TAB>end_line<TAB>id<TAB>title`，按 `Read(path, offset=line, limit=end_line-line+1)` 精确读。索引 miss 再 Grep system_facts 兜底。

## 查找记录（本阶段必须产出）

边查边记，落 `docs/prd/<prd_id>/process/source-lookup-record.md`，模板 `product-prd-framework/06_prd_templates/source_lookup_record_template.md`。

- 每查一个关键口径记一行：要确定什么、在哪查的（具体文件 + 行号或节锚点）、查到没有、结果是什么。**没查到也要留一行**，写清在哪查过。
- 这是查知识库的顺手产物，不是额外作业：查完再回头补，会被机械校验挡住（标「查到」的文件必须在读取账本里有访问记录）。
- 查不到又会影响流程主干的口径，进第 3 部分并当场问 PM，不要自己拍默认值。

**这份清单缺失或第 1 部分没有数据行，`/draft` 写正文时会被硬拦。** 本阶段不产出，下一阶段必然卡住。

## 能力地图使用

- 每个需求点都要判断是否需要能力路由；写账、回滚、跨域、展示口径、后台配置默认需要。
- 输出影响范围时引用 `capability-map/capability-index.yaml` 的能力 ID、候选仓库和阻塞依赖。
- 能力地图没有覆盖但域包或 system facts 有证据时，写“能力地图待补”而不是编造路由。

## Reviewer 使用

- 初稿后用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 检查来源、边界、业务语言和确认点质量。
- 对命中域使用对应域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md`；finance 主域再追加 `product-prd-framework/07_reviewers/domain_reviewers/finance_prd_reviewer.md`。
- Reviewer 发现的问题进入“待确认/风险/需补证据”，不得静默吞掉。

## 输出规则

- 输出需求点、改动点、问题点、影响范围、已自决默认和阻塞项。
- 必须同时交 `docs/prd/<prd_id>/process/source-lookup-record.md`（见上「查找记录」节）。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
