---
name: card-question-router
description: 把 PRD 分析中产生的追问路由到正确的干系人——产品/业务/研发/产研讨论。基于知识库判定每个问题该问谁。这是 extract/draft 生成追问后的路由环节。只判归属打标签，不生成追问内容、不过滤越界（那是 card-scope-filter）。
when_to_use: |
  - Phase 2 知识接地后仍有模糊/缺失项需澄清，逐条路由
  - 用户给一批问题问"这些分别该问谁"
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep"]
---

# Question Router — 追问路由引擎

本 skill 先判候选问题是否应被问出；能自决的直接标为不追问，剩余问题再判该由产品经理、业务负责人还是研发团队回答。

## When to invoke

- **Scenario A — Phase 2 generates questions.** After knowledge grounding, some items are still ambiguous or missing. Route each question to the correct party.
- **Scenario B — Manual routing request.** User provides a list of questions and asks "这些问题分别该问谁".

## Routing Rules

Read `knowledge/core/global.md` to understand the system's technical capabilities and hard constraints.
Read `knowledge/product-prd-framework/PM_AGENT.md` and matched `knowledge/product-prd-framework/03_domain_packs/{module}/` to understand the product's boundaries ("不做什么") and responsibilities.

| Route | Tag | Criteria | Examples |
|-------|-----|----------|----------|
| 自决 | `✅ 自决` | BRD 原文/结构、Core/判断卡、卡中台红线、Constitution/learned-rules 或行业标准已能回答 | "券前券后价格语义是否由卡中台判断？" |
| 产品 | `[产品]` | 只有人的主观意图、业务取舍、外部优先级才能决定的产品问题 | "余额为0的卡是否对用户展示？" "异常时是否允许用户继续下单？" |
| 业务 | `[业务]` | Business rule definition: rules PM cannot define alone, compliance, process ownership | "冻结后收益归属谁？" "submemberinfo数据源？" |
| 研发 | `[研发]` | Technical feasibility: performance, architecture risk, implementation cost | "QPS 9000下缓存策略？" "两种调用链路选哪个？" |
| 产研 | `🔧 待产研讨论` | Technical constraint that impacts product design | "串行调用链路耗时过长影响用户体验" |

## Decision Logic

For each question, evaluate:
0. **Can we decide it from evidence?** Apply `knowledge/process/reality-grounding.md` self-check: BRD text/structure, Core/judgment cards, card-platform red lines, Constitution/learned-rules, or industry/domain standard. If yes → `✅ 自决`; include the answer and source, do not put it into the blocking question list.
1. **Is it only decidable by PM's intent/trade-off/external priority?** → `[产品]`
2. **Is it a business rule only business owner can define?** → `[业务]`
3. **Is it about technical feasibility/constraint?** → `[研发]`
4. **Does a tech issue force a product design change?** → `🔧 待产研讨论`

## Output Format

Return each question with its route tag, rationale, and affected requirement:

```
| # | Question | Route | Rationale | Affected Requirement |
|---|----------|-------|-----------|---------------------|
| 1 | {question} | [产品] | {why this route} | {R-N} |
```

For `✅ 自决`, fill `Rationale` with `{answer}；依据：{source}` and explicitly state it should be removed from the blocking question list.
