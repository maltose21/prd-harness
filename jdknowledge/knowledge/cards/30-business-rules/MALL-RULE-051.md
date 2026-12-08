---
schema_version: 1
id: MALL-RULE-051
type: business-rule
title: fin-point-mall · data-model · TRD…
domain: mall
tags:
- data-model
- TRD-批次1-fin-point-mall
- mall
- fin-point-mall:data-model#TRD-批次1-fin-point-mall
summary: '[TRD-批次1-fin-point-mall] - promo cost detail :活动商品促销成本分摊记录，京豆商城提报后供下单透传通下（来源:TRD-2026-H1-1-京豆商城设计）。 - jingbean cost
  detail :活动商品京豆成本分摊记录，需同步到活动商品缓存并在兑换提单时读取（来源…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/data-model.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:data-model#TRD-批次1-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: section
  trigger: TRD-批次1-fin-point-mall
  conclusion: '[TRD-批次1-fin-point-mall] - promo cost detail :活动商品促销成本分摊记录，京豆商城提报后供下单透传通下（来源:TRD-2026-H1-1-京豆商城设计）。 - jingbean
    cost detail :活动商品京豆成本分摊记录，需同步到活动商品缓存并在兑换提单时读取（来源…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · data-model · TRD…

## 定义
[TRD-批次1-fin-point-mall] - promo cost detail :活动商品促销成本分摊记录，京豆商城提报后供下单透传通下（来源:TRD-2026-H1-1-京豆商城设计）。 - jingbean cost detail :活动商品京豆成本分摊记录，需同步到活动商品缓存并在兑换提单时读取（来源…

## 结构
#### [TRD-批次1-fin-point-mall]

- `promo_cost_detail`:活动商品促销成本分摊记录，京豆商城提报后供下单透传通下（来源:TRD-2026-H1-1-京豆商城设计）。
- `jingbean_cost_detail`:活动商品京豆成本分摊记录，需同步到活动商品缓存并在兑换提单时读取（来源:TRD-2026-H1-1-京豆商城设计）。
- `enable_daily_exchange_time`:租户/活动每日兑换时间段开关，0关闭、1开启（来源:TRD-2026-H1-1-京豆商城设计）。
- `daily_exchange_time_slots`:每日可兑时间段JSON列表，兑换时用于当天时段校验（来源:TRD-2026-H1-1-京豆商城设计）。
- `rollbackType`:取消兑换回滚类型，0默认回收权益且退积分，1仅退积分不回收权益（来源:TRD-2026-H1-5-取消兑换回滚标识）。
- `fin_exchange_order_logistics.user_phone_encrypt`:plus异业手机号-手机号模式订单物流表加密手机号字段（来源:TRD-2026-H2-15-异业手机号模式）。
- `address_detail_encrypt`:兑换单物流地址密文字段，治理要求明文字段下线且不同时保留明文密文双态（来源:TRD-2026-H2-7-地址加密）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/data-model.md#TRD-批次1-fin-point-mall` |
