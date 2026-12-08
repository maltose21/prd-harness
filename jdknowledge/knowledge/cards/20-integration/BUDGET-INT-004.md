---
schema_version: 1
id: BUDGET-INT-004
type: integration
title: jingbean erp · capabilities · TRD…
domain: budget
tags:
- capabilities
- TRD-批次4-jingbean_erp
- budget
- jingbean_erp:capabilities#TRD-批次4-jingbean_erp
summary: '[TRD-批次4-jingbean erp] - TRD-2026-H1-28能力：P域承接积分商城库存清单合并的预算/活动侧验收，代码锚点不足时按[需确认]处理。 - TRD-2025-Q4能力：ERP订单迁移需要消费订单完成、取消、退款、POP出库、自营出库、对账六类消息并更新兑换单状态。
  - TRD-2025-…'
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/capabilities.md#TRD-批次4-jingbean_erp
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean_erp:capabilities#TRD-批次4-jingbean_erp
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/capabilities.md
  legacy_line: 26
  legacy_end_line: 32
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

# jingbean erp · capabilities · TRD…

## 定义
[TRD-批次4-jingbean erp] - TRD-2026-H1-28能力：P域承接积分商城库存清单合并的预算/活动侧验收，代码锚点不足时按[需确认]处理。 - TRD-2025-Q4能力：ERP订单迁移需要消费订单完成、取消、退款、POP出库、自营出库、对账六类消息并更新兑换单状态。 - TRD-2025-…

## 结构
#### [TRD-批次4-jingbean_erp]

- TRD-2026-H1-28能力：P域承接积分商城库存清单合并的预算/活动侧验收，代码锚点不足时按[需确认]处理。
- TRD-2025-Q4能力：ERP订单迁移需要消费订单完成、取消、退款、POP出库、自营出库、对账六类消息并更新兑换单状态。
- TRD-2025-Q4能力：迁移切量按pin维度控制，新老服务通过分布式锁抢占同一兑换单同类消息。
- TRD-2025-Q4能力：对账消息积压时应过滤已完成订单状态，避免无效消息放大积压。
- TRD-批次4能力：jingbean_erp当前可作为预算活动、余额阈值和申请部门字段的事实入口，订单MQ实现需跨仓复核。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/capabilities.md#TRD-批次4-jingbean_erp` |
