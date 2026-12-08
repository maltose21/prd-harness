---
schema_version: 1
id: MALL-RULE-011
type: business-rule
title: 开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段
domain: mall
tags:
- 开启每日兑换时间段后
- 活动商品校验需同时满足活动周期和当天可兑时间段
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R008
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderCommandApiImpl.submitExchange
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段

## 定义
开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段

## 结构
- [fin-point-mall-R008] `ExchangeOrderCommandApiImpl.submitExchange`:开启每日兑换时间段后，活动商品校验需同时满足活动周期和当天可兑时间段(来源:TRD-2026-H1-1-京豆商城设计,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
