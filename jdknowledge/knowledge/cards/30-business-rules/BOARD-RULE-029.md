---
schema_version: 1
id: BOARD-RULE-029
type: business-rule
title: jpos-board · common-risks · TRD-批…
domain: board
tags:
- common-risks
- TRD-批次5-jpos-board
- board
- jpos-board:common-risks#TRD-批次5-jpos-board
summary: '[TRD-批次5-jpos-board] - TRD-2026-H1-11缺少 stat activity detail d 复合索引会导致看板统计查询全表扫描，直接引发慢SQL或查询失败。 - TRD-2025-Q2-13没有domain维度会让“谁花了钱、用于什么”无法复盘，PRD需把费用归因作为验收口径。
  -…'
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/common-risks.md#TRD-批次5-jpos-board
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board:common-risks#TRD-批次5-jpos-board
  legacy_type: section
  legacy_path: applications/jpos-board/system_facts/common-risks.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jpos-board
  rule_type: section
  trigger: TRD-批次5-jpos-board
  conclusion: '[TRD-批次5-jpos-board] - TRD-2026-H1-11缺少 stat activity detail d 复合索引会导致看板统计查询全表扫描，直接引发慢SQL或查询失败。 - TRD-2025-Q2-13没有domain维度会让“谁花了钱、用于什么”无法复盘，PRD需把费用归因作为验收口径。
    -…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jpos-board · common-risks · TRD-批…

## 定义
[TRD-批次5-jpos-board] - TRD-2026-H1-11缺少 stat activity detail d 复合索引会导致看板统计查询全表扫描，直接引发慢SQL或查询失败。 - TRD-2025-Q2-13没有domain维度会让“谁花了钱、用于什么”无法复盘，PRD需把费用归因作为验收口径。 -…

## 结构
#### [TRD-批次5-jpos-board]

- TRD-2026-H1-11缺少`stat_activity_detail_d`复合索引会导致看板统计查询全表扫描，直接引发慢SQL或查询失败。
- TRD-2025-Q2-13没有domain维度会让“谁花了钱、用于什么”无法复盘，PRD需把费用归因作为验收口径。
- TRD-2025-Q3-19大数据升级只改执行引擎不改看板口径，否则历史趋势会出现不可解释断点。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/common-risks.md#TRD-批次5-jpos-board` |
