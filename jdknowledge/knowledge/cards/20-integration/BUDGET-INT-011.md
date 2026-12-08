---
schema_version: 1
id: BUDGET-INT-011
type: integration
title: jingbean erp · responsibilities ·…（4）
domain: budget
tags:
- responsibilities
- TRD-批次4-jingbean_erp
- budget
- jingbean_erp:responsibilities#TRD-批次4-jingbean_erp
summary: '[TRD-批次4-jingbean erp] - TRD-2026-H1-28职责：jingbean erp负责预算活动创建字段、余额阈值预警和关注人通知，库存清单合并需以此约束活动资金侧。 - TRD-2025-Q4职责：ERP订单迁移在P域登记，PRD需明确预算活动侧与订单消息消费侧的边界并标注实现仓待复核。
  -…'
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/responsibilities.md#TRD-批次4-jingbean_erp
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean_erp:responsibilities#TRD-批次4-jingbean_erp
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 29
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

# jingbean erp · responsibilities ·…（4）

## 定义
[TRD-批次4-jingbean erp] - TRD-2026-H1-28职责：jingbean erp负责预算活动创建字段、余额阈值预警和关注人通知，库存清单合并需以此约束活动资金侧。 - TRD-2025-Q4职责：ERP订单迁移在P域登记，PRD需明确预算活动侧与订单消息消费侧的边界并标注实现仓待复核。 -…

## 结构
#### [TRD-批次4-jingbean_erp]

- TRD-2026-H1-28职责：jingbean_erp负责预算活动创建字段、余额阈值预警和关注人通知，库存清单合并需以此约束活动资金侧。
- TRD-2025-Q4职责：ERP订单迁移在P域登记，PRD需明确预算活动侧与订单消息消费侧的边界并标注实现仓待复核。
- TRD-2025-Q4职责：订单完成/出库/对账类消息只修改兑换单状态，取消/退款类消息需调用取消链路并触发积分回滚。
- TRD-2025-Q4职责：新老订单兼容期间老服务处理老订单，新服务可处理新老订单，切量过程需保留幂等校验。
- TRD-批次4职责：P域PRD不得把上线方案中的fin-point-mall代码类直接归属为jingbean_erp源码事实。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/responsibilities.md#TRD-批次4-jingbean_erp` |
