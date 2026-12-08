---
schema_version: 1
id: BOARD-RULE-032
type: business-rule
title: jpos-board · data-model · TRD-批次5…
domain: board
tags:
- data-model
- TRD-批次5-jpos-board
- board
- jpos-board:data-model#TRD-批次5-jpos-board
summary: '[TRD-批次5-jpos-board] - TRD-2025-Q2-13看板指标应包含domain、投放点位、触点领取、核销使用和费用范围。 - TRD-2026-H1-11 stat activity detail d
  查询涉及business type、yn、event date、activity id等字段，…'
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/data-model.md#TRD-批次5-jpos-board
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board:data-model#TRD-批次5-jpos-board
  legacy_type: section
  legacy_path: applications/jpos-board/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jpos-board
  rule_type: section
  trigger: TRD-批次5-jpos-board
  conclusion: '[TRD-批次5-jpos-board] - TRD-2025-Q2-13看板指标应包含domain、投放点位、触点领取、核销使用和费用范围。 - TRD-2026-H1-11 stat activity detail
    d 查询涉及business type、yn、event date、activity id等字段，…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jpos-board · data-model · TRD-批次5…

## 定义
[TRD-批次5-jpos-board] - TRD-2025-Q2-13看板指标应包含domain、投放点位、触点领取、核销使用和费用范围。 - TRD-2026-H1-11 stat activity detail d 查询涉及business type、yn、event date、activity id等字段，…

## 结构
#### [TRD-批次5-jpos-board]

- TRD-2025-Q2-13看板指标应包含domain、投放点位、触点领取、核销使用和费用范围。
- TRD-2026-H1-11`stat_activity_detail_d`查询涉及business_type、yn、event_date、activity_id等字段，索引设计应覆盖筛选条件。
- TRD-2025-Q3-19 Spark3.4任务清单以任务id和任务名称标识待升级作业，展示侧需保留任务归属。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/data-model.md#TRD-批次5-jpos-board` |
