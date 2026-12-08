---
schema_version: 1
id: SHOPPINGBEANS-RULE-035
type: business-rule
title: 支付完成页预返扣减236，订单前预返不扣
domain: shoppingbeans
tags:
- 支付完成页预返扣减236
- 订单前预返不扣
- 购物返豆
- 返豆计算
- 返豆
- 赠豆
- 改价返豆
- 调价扣减
summary: 支付完成页预返扣减236：订单支付完成页的京豆预返，实付金额需扣减236-调价优惠；订单前预返（商详/购物车/结算页）不涉及扣减；需注意OCS调价数据计算中获取不到时的降级策略。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-10'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R032
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 46
  legacy_end_line: 46
  last_verified_basis: legacy_last_verified
  code_anchor: PRD-20需求2
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 支付完成页预返扣减236：订单支付完成页的京豆预返，实付金额需扣减236-调价优惠；订单前预返（商详/购物车/结算页）不涉及扣减；需注意OCS调价数据计算中获取不到时的降级策略。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 支付完成页预返扣减236，订单前预返不扣

## 定义
支付完成页预返扣减236：订单支付完成页的京豆预返，实付金额需扣减236-调价优惠；订单前预返（商详/购物车/结算页）不涉及扣减；需注意OCS调价数据计算中获取不到时的降级策略。

## 结构
- [admin.shoppingbeans.jd.local-R032] 支付完成页预返扣减236：订单支付完成页的京豆预返，实付金额需扣减236-调价优惠；订单前预返（商详/购物车/结算页）不涉及扣减；需注意OCS调价数据计算中获取不到时的降级策略。(来源:PRD-20 V1.1需求2,业务规则未代码确认,last_verified:2026-09-10)

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
