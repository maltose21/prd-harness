---
schema_version: 1
id: BUDGET-INT-007
type: integration
title: jingbean erp · events · TRD-批次4-j…
domain: budget
tags:
- events
- TRD-批次4-jingbean_erp
- budget
- jingbean_erp:events#TRD-批次4-jingbean_erp
summary: '[TRD-批次4-jingbean erp] - TRD-2025-Q4事件事实：ERP订单迁移覆盖订单完成、订单取消、订单退款、POP出库、自营出库和订单对账六类MQ事件。 - TRD-2025-Q4事件事实：重试MQ前先判断兑换单是否已经处于目标状态，已完成则丢弃重复消息。
  - TRD-2025-Q4事件事实：订…'
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/events.md#TRD-批次4-jingbean_erp
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean_erp:events#TRD-批次4-jingbean_erp
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/events.md
  legacy_line: 13
  legacy_end_line: 19
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: jingbean_erp
  upstream: jingbean_erp
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · events · TRD-批次4-j…

## 定义
[TRD-批次4-jingbean erp] - TRD-2025-Q4事件事实：ERP订单迁移覆盖订单完成、订单取消、订单退款、POP出库、自营出库和订单对账六类MQ事件。 - TRD-2025-Q4事件事实：重试MQ前先判断兑换单是否已经处于目标状态，已完成则丢弃重复消息。 - TRD-2025-Q4事件事实：订…

## 结构
#### [TRD-批次4-jingbean_erp]

- TRD-2025-Q4事件事实：ERP订单迁移覆盖订单完成、订单取消、订单退款、POP出库、自营出库和订单对账六类MQ事件。
- TRD-2025-Q4事件事实：重试MQ前先判断兑换单是否已经处于目标状态，已完成则丢弃重复消息。
- TRD-2025-Q4事件事实：订单取消/退款事件触发兑换取消链路，后续再处理积分回滚。
- TRD-2026-H1-28事件事实：活动余额阈值预警通过关注人ERP通知，库存清单影响预算时需要挂到预警链路。
- TRD-批次4事件事实：P域旧文MQ事件实现需后续跨仓确认，本目录先保留订单状态推进和回滚触发语义。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/events.md#TRD-批次4-jingbean_erp` |
