---
schema_version: 1
id: MEALCARD-RULE-021
type: business-rule
title: scope boundary · 本域管什么（2）
domain: meal-card
tags:
- 本域管什么
- meal-card
- scope_boundary:本域管什么
summary: 本域管什么 - 饭卡及品牌饭卡在外卖相关触点的可用性、推荐、充值和使用结果。 - 直接充、代我充、超级月卡三种模式的业务差异和互斥关系。 - 用户是否能感知到卡、优惠、次数、余额，以及哪些场景必须隐藏卡维度。 - 超级月卡的次数权益、次数不足、余额不足、自动触发优惠的业务结果。
  - 品牌饭卡在门详、购物车、结算、到手…
confidence: tentative
source_refs:
- knowledge/product-prd-framework/03_domain_packs/meal-card/scope_boundary.md#本域管什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: scope_boundary:本域管什么
  legacy_type: section
  legacy_path: product-prd-framework/03_domain_packs/meal-card/scope_boundary.md
  legacy_line: 3
  legacy_end_line: 11
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 本域管什么
  conclusion: 本域管什么 - 饭卡及品牌饭卡在外卖相关触点的可用性、推荐、充值和使用结果。 - 直接充、代我充、超级月卡三种模式的业务差异和互斥关系。 - 用户是否能感知到卡、优惠、次数、余额，以及哪些场景必须隐藏卡维度。 - 超级月卡的次数权益、次数不足、余额不足、自动触发优惠的业务结果。
    - 品牌饭卡在门详、购物车、结算、到手…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# scope boundary · 本域管什么（2）

## 定义
本域管什么 - 饭卡及品牌饭卡在外卖相关触点的可用性、推荐、充值和使用结果。 - 直接充、代我充、超级月卡三种模式的业务差异和互斥关系。 - 用户是否能感知到卡、优惠、次数、余额，以及哪些场景必须隐藏卡维度。 - 超级月卡的次数权益、次数不足、余额不足、自动触发优惠的业务结果。 - 品牌饭卡在门详、购物车、结算、到手…

## 结构
#### 本域管什么

- 饭卡及品牌饭卡在外卖相关触点的可用性、推荐、充值和使用结果。
- 直接充、代我充、超级月卡三种模式的业务差异和互斥关系。
- 用户是否能感知到卡、优惠、次数、余额，以及哪些场景必须隐藏卡维度。
- 超级月卡的次数权益、次数不足、余额不足、自动触发优惠的业务结果。
- 品牌饭卡在门详、购物车、结算、到手价等触点的推荐与展示边界。
- 饭卡需求与充值、推荐、结算等域之间的职责衔接。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-prd-framework/03_domain_packs/meal-card/scope_boundary.md#本域管什么` |
