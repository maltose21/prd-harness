---
schema_version: 1
id: FINANCE-INT-025
type: integration
title: jifen-soa · responsibilities · 不做…
domain: finance
tags:
- responsibilities
- 不做什么
- finance
- jifen-soa:responsibilities#不做什么
summary: 不做什么 - 不负责积分商城兑换订单的商品、库存和订单生命周期。 - 不负责新 DDD 兑换链路的订单编排。 - 不直接替 PM 定义新的京豆计价规则；规则需落到活动/抵扣配置或下游账本能力。
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/responsibilities.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · responsibilities · 不做…

## 定义
不做什么 - 不负责积分商城兑换订单的商品、库存和订单生命周期。 - 不负责新 DDD 兑换链路的订单编排。 - 不直接替 PM 定义新的京豆计价规则；规则需落到活动/抵扣配置或下游账本能力。

## 结构
#### 不做什么

- 不负责积分商城兑换订单的商品、库存和订单生命周期。
- 不负责新 DDD 兑换链路的订单编排。
- 不直接替 PM 定义新的京豆计价规则；规则需落到活动/抵扣配置或下游账本能力。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/responsibilities.md#不做什么` |
