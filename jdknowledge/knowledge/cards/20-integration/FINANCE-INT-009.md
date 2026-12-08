---
schema_version: 1
id: FINANCE-INT-009
type: integration
title: bean-deduction-rule · responsibil…
domain: finance
tags:
- responsibilities
- 做什么
- finance
- bean-deduction-rule:responsibilities#做什么
summary: 做什么 - 提供京豆抵扣规则查询、试算、分摊、站点/渠道/用户规则和后台保存能力。 - 支持按 SKU、费用项、云站点、全球购等条件计算可用豆。 - 向订单/结算侧提供规则计算和预估到手价。
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  upstream: bean-deduction-rule
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · responsibil…

## 定义
做什么 - 提供京豆抵扣规则查询、试算、分摊、站点/渠道/用户规则和后台保存能力。 - 支持按 SKU、费用项、云站点、全球购等条件计算可用豆。 - 向订单/结算侧提供规则计算和预估到手价。

## 结构
#### 做什么

- 提供京豆抵扣规则查询、试算、分摊、站点/渠道/用户规则和后台保存能力。
- 支持按 SKU、费用项、云站点、全球购等条件计算可用豆。
- 向订单/结算侧提供规则计算和预估到手价。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/responsibilities.md#做什么` |
