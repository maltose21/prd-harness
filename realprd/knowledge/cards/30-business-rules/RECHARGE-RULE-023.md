---
schema_version: 1
id: RECHARGE-RULE-023
type: business-rule
title: scope boundary · 本域管什么（4）
domain: recharge
tags:
- 本域管什么
- recharge
- scope_boundary:本域管什么
summary: 本域管什么 - 用户选择充值档位、提交充值、支付跳转、到账结果和订单状态。 - 普通充值、送礼充值、转赠承接、膨胀金转充、信用充值、周期充值的业务差异。 - 不同卡类型支持哪些充值方式，以及不支持组合的拒绝结果。 - 充值前资源占用、下单失败恢复、支付后履约和到账通知的产品结果。
  - 本金、赠金、膨胀金、转赠红包等资…
confidence: tentative
source_refs:
- knowledge/product-prd-framework/03_domain_packs/recharge/scope_boundary.md#本域管什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: scope_boundary:本域管什么
  legacy_type: section
  legacy_path: product-prd-framework/03_domain_packs/recharge/scope_boundary.md
  legacy_line: 3
  legacy_end_line: 11
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 本域管什么
  conclusion: 本域管什么 - 用户选择充值档位、提交充值、支付跳转、到账结果和订单状态。 - 普通充值、送礼充值、转赠承接、膨胀金转充、信用充值、周期充值的业务差异。 - 不同卡类型支持哪些充值方式，以及不支持组合的拒绝结果。 -
    充值前资源占用、下单失败恢复、支付后履约和到账通知的产品结果。 - 本金、赠金、膨胀金、转赠红包等资…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# scope boundary · 本域管什么（4）

## 定义
本域管什么 - 用户选择充值档位、提交充值、支付跳转、到账结果和订单状态。 - 普通充值、送礼充值、转赠承接、膨胀金转充、信用充值、周期充值的业务差异。 - 不同卡类型支持哪些充值方式，以及不支持组合的拒绝结果。 - 充值前资源占用、下单失败恢复、支付后履约和到账通知的产品结果。 - 本金、赠金、膨胀金、转赠红包等资…

## 结构
#### 本域管什么

- 用户选择充值档位、提交充值、支付跳转、到账结果和订单状态。
- 普通充值、送礼充值、转赠承接、膨胀金转充、信用充值、周期充值的业务差异。
- 不同卡类型支持哪些充值方式，以及不支持组合的拒绝结果。
- 充值前资源占用、下单失败恢复、支付后履约和到账通知的产品结果。
- 本金、赠金、膨胀金、转赠红包等资金来源和去向。
- 充值域与推荐、我的卡、转赠、饭卡等域的入口和结果衔接。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-prd-framework/03_domain_packs/recharge/scope_boundary.md#本域管什么` |
