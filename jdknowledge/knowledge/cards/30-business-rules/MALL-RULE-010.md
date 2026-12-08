---
schema_version: 1
id: MALL-RULE-010
type: business-rule
title: 活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传…
domain: mall
tags:
- 活动商品存在促销成本分摊和京豆成本分摊时
- 兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026）
- plus
- PLUS会员
- 资产侧
- 验资
- 积分洗京豆
- 资产洗豆
summary: 活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026）
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R007
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderCommandApiImpl.submitExchange
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传…

## 定义
活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026）

## 结构
- [fin-point-mall-R007] `ExchangeOrderCommandApiImpl.submitExchange`:活动商品存在促销成本分摊和京豆成本分摊时，兑换提单需把分摊信息透传给通下并写入新的sendPay链路；成本分摊仅京豆通业务组写入（见R026）(来源:TRD-2026-H1-1-京豆商城设计+代码同步2026-11,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
