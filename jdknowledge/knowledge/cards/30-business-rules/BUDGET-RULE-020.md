---
schema_version: 1
id: BUDGET-RULE-020
type: business-rule
title: jingbean erp · data-model · TRD-批…
domain: budget
tags:
- data-model
- TRD-批次4-jingbean_erp
- budget
- jingbean_erp:data-model#TRD-批次4-jingbean_erp
summary: '[TRD-批次4-jingbean erp] - TRD-2026-H1-28数据事实：创建预算活动至少包含申请人ERP、申请额度、一级/二级部门、业务名称、活动起止时间等字段。 - TRD-2026-H1-28数据事实：活动余额预警依赖activityId、jingBeanbusinessId、balance、al…'
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/data-model.md#TRD-批次4-jingbean_erp
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp:data-model#TRD-批次4-jingbean_erp
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: jingbean_erp
  rule_type: section
  trigger: TRD-批次4-jingbean_erp
  conclusion: '[TRD-批次4-jingbean erp] - TRD-2026-H1-28数据事实：创建预算活动至少包含申请人ERP、申请额度、一级/二级部门、业务名称、活动起止时间等字段。 - TRD-2026-H1-28数据事实：活动余额预警依赖activityId、jingBeanbusinessId、balance、al…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · data-model · TRD-批…

## 定义
[TRD-批次4-jingbean erp] - TRD-2026-H1-28数据事实：创建预算活动至少包含申请人ERP、申请额度、一级/二级部门、业务名称、活动起止时间等字段。 - TRD-2026-H1-28数据事实：活动余额预警依赖activityId、jingBeanbusinessId、balance、al…

## 结构
#### [TRD-批次4-jingbean_erp]

- TRD-2026-H1-28数据事实：创建预算活动至少包含申请人ERP、申请额度、一级/二级部门、业务名称、活动起止时间等字段。
- TRD-2026-H1-28数据事实：活动余额预警依赖activityId、jingBeanbusinessId、balance、alarmBalance和关注人ERP列表。
- TRD-2025-Q4数据事实：ERP订单迁移消息以订单号、pin、订单状态和消息类型区分完成、取消、退款、出库、对账场景。
- TRD-2025-Q4数据事实：迁移幂等以pin+订单号和目标状态判断为核心，重复MQ需先确认是否已达目标状态。
- TRD-2025-Q4数据事实：MQ配置项在原文中出现，但本目录只保留业务消息模型，具体配置字段以实现仓复核为准。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/data-model.md#TRD-批次4-jingbean_erp` |
