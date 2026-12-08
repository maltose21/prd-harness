---
schema_version: 1
id: SHOPPINGBEANS-INT-017
type: integration
title: admin.shoppingbeans.jd.local · re…
domain: shoppingbeans
tags:
- responsibilities
- 做什么
- shoppingbeans
- admin.shoppingbeans.jd.local:responsibilities#做什么
summary: 做什么 - 处理订单维度台账、Plus/黔货出山等购物返豆计算、ACF 台账写入和退款返豆处理。 - 提供 SKU 商业化积分异步查询和订单发豆列表查询。 - 维护手工采集、返利活动、订单/退款消息重复处理。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · re…

## 定义
做什么 - 处理订单维度台账、Plus/黔货出山等购物返豆计算、ACF 台账写入和退款返豆处理。 - 提供 SKU 商业化积分异步查询和订单发豆列表查询。 - 维护手工采集、返利活动、订单/退款消息重复处理。

## 结构
#### 做什么

- 处理订单维度台账、Plus/黔货出山等购物返豆计算、ACF 台账写入和退款返豆处理。
- 提供 SKU 商业化积分异步查询和订单发豆列表查询。
- 维护手工采集、返利活动、订单/退款消息重复处理。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md#做什么` |
