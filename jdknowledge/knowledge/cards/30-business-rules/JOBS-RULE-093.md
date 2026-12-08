---
schema_version: 1
id: JOBS-RULE-093
type: business-rule
title: newsoa.jpos · data-model · TRD-批次…
domain: jobs
tags:
- data-model
- TRD-批次4-newsoa.jpos
- jobs
- newsoa.jpos:data-model#TRD-批次4-newsoa.jpos
summary: '[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-06数据事实：activity cost belong.fourth dept id为四级成本核心字段，下游bdm jdr sch jpos activity
  cost belong需同步消费。 - TRD-2025-Q2-27数据事实：acti…'
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/data-model.md#TRD-批次4-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:data-model#TRD-批次4-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/data-model.md
  legacy_line: 16
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newsoa.jpos
  rule_type: section
  trigger: TRD-批次4-newsoa.jpos
  conclusion: '[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-06数据事实：activity cost belong.fourth dept id为四级成本核心字段，下游bdm jdr sch jpos
    activity cost belong需同步消费。 - TRD-2025-Q2-27数据事实：acti…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · data-model · TRD-批次…

## 定义
[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-06数据事实：activity cost belong.fourth dept id为四级成本核心字段，下游bdm jdr sch jpos activity cost belong需同步消费。 - TRD-2025-Q2-27数据事实：acti…

## 结构
#### [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-06数据事实：activity_cost_belong.fourth_dept_id为四级成本核心字段，下游bdm_jdr_sch_jpos_activity_cost_belong需同步消费。
- TRD-2025-Q2-27数据事实：activity_rules_items的arid、itype、strings是规则项唯一维度，重复pin不能生成同维度多行。
- TRD-2025-Q2-27数据事实：repeatPinDetailList保存每个重复pin对应的businessBill1、businessBill2、perNum，供worker逐条执行。
- TRD-2026-H1-17数据事实：科技主体由DUCC配置承载，PRD需写配置key、默认值和非法配置影响。
- TRD-2026-H1-15数据事实：配置简化不新增DDL，库存相关状态变化主要落在既有活动、活动商品和库存缓存模型。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/data-model.md#TRD-批次4-newsoa.jpos` |
