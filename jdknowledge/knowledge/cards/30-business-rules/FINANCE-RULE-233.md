---
schema_version: 1
id: FINANCE-RULE-233
type: business-rule
title: newadmin.jpos · data-model · TRD-…
domain: finance
tags:
- data-model
- TRD-批次4-newadmin.jpos
- finance
- newadmin.jpos:data-model#TRD-批次4-newadmin.jpos
summary: '[TRD-批次4-newadmin.jpos] - TRD-2025-Q1-06数据事实：activity cost belong新增fourth dept id字段，四级成本需求会影响下游bdm/fdm调度表消费。 - TRD-2025-Q2-27数据事实：重复pin聚合维度是pin、businessBill1、b…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/data-model.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:data-model#TRD-批次4-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/data-model.md
  legacy_line: 18
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newadmin.jpos
  rule_type: section
  trigger: TRD-批次4-newadmin.jpos
  conclusion: '[TRD-批次4-newadmin.jpos] - TRD-2025-Q1-06数据事实：activity cost belong新增fourth dept id字段，四级成本需求会影响下游bdm/fdm调度表消费。
    - TRD-2025-Q2-27数据事实：重复pin聚合维度是pin、businessBill1、b…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · data-model · TRD-…

## 定义
[TRD-批次4-newadmin.jpos] - TRD-2025-Q1-06数据事实：activity cost belong新增fourth dept id字段，四级成本需求会影响下游bdm/fdm调度表消费。 - TRD-2025-Q2-27数据事实：重复pin聚合维度是pin、businessBill1、b…

## 结构
#### [TRD-批次4-newadmin.jpos]

- TRD-2025-Q1-06数据事实：activity_cost_belong新增fourth_dept_id字段，四级成本需求会影响下游bdm/fdm调度表消费。
- TRD-2025-Q2-27数据事实：重复pin聚合维度是pin、businessBill1、businessBill2，聚合后豆数需进入活动规则明细上下文。
- TRD-2025-Q2-27数据事实：activity_rules_items在同一arid、itype、strings维度只保留一条规则项，重复发放量不应拆成重复行。
- TRD-2026-H1-21数据事实：MKT子任务响应包含taskId、feeCategoryFirst、feeCategorySecond、feeCategoryThird四类展示字段。
- TRD-2026-H1-10数据事实：pointsBusinessConfigMaps配置承载pointsType、tenantId、callerId、businessId、key、name等用户积分查询下拉数据。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/data-model.md#TRD-批次4-newadmin.jpos` |
