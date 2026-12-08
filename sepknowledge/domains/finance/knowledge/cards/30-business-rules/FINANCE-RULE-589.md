---
schema_version: 1
id: FINANCE-RULE-589
type: business-rule
title: MS7 指定价订单绕过促销引擎
domain: finance
tags:
- MS7
- 指定价订单绕过促销引擎兑换价低于京东价时是否走
- 指定价直传
- 绕过促销引擎
- 不建促销
- 不传促销id
- 订单只带一个指定价
- finance
summary: 兑换价低于京东价时是否走"指定价直传"绕过促销引擎（不建促销/不传促销id/订单只带一个指定价）？绕过的代价（不支持下单比价、采销无感知）如何补偿通知？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#多策略类因子（补充：MS7-MS8 积分商城专属）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-MS7
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 多策略类因子（补充：MS7-MS8 积分商城专属）
  conclusion: 兑换价低于京东价时是否走"指定价直传"绕过促销引擎（不建促销/不传促销id/订单只带一个指定价）？绕过的代价（不支持下单比价、采销无感知）如何补偿通知？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# MS7 指定价订单绕过促销引擎

## 定义
兑换价低于京东价时是否走"指定价直传"绕过促销引擎（不建促销/不传促销id/订单只带一个指定价）？绕过的代价（不支持下单比价、采销无感知）如何补偿通知？

## 结构
| MS7 | 指定价订单绕过促销引擎 | 兑换价低于京东价时是否走"指定价直传"绕过促销引擎（不建促销/不传促销id/订单只带一个指定价）？绕过的代价（不支持下单比价、采销无感知）如何补偿通知？ | 采销对低价无感知、丢比价能力且无告知 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#多策略类因子（补充：MS7-MS8 积分商城专属）` |
