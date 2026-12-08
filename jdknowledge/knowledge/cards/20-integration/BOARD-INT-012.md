---
schema_version: 1
id: BOARD-INT-012
type: integration
title: jpos-board · capabilities · TRD-批…
domain: board
tags:
- capabilities
- TRD-批次5-jpos-board
- board
- jpos-board:capabilities#TRD-批次5-jpos-board
summary: '[TRD-批次5-jpos-board] - TRD-2025-Q2-13 jpos-board需要支持按domain查看各系统发资产费用、投放点位、领取和核销效率。 - TRD-2026-H1-11看板侧涉及 stat activity
  detail d 查询，需使用business type、yn、activit…'
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/capabilities.md#TRD-批次5-jpos-board
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board:capabilities#TRD-批次5-jpos-board
  legacy_type: section
  legacy_path: applications/jpos-board/system_facts/capabilities.md
  legacy_line: 25
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jpos-board
  upstream: jpos-board
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jpos-board · capabilities · TRD-批…

## 定义
[TRD-批次5-jpos-board] - TRD-2025-Q2-13 jpos-board需要支持按domain查看各系统发资产费用、投放点位、领取和核销效率。 - TRD-2026-H1-11看板侧涉及 stat activity detail d 查询，需使用business type、yn、activit…

## 结构
#### [TRD-批次5-jpos-board]

- TRD-2025-Q2-13 jpos-board需要支持按domain查看各系统发资产费用、投放点位、领取和核销效率。
- TRD-2026-H1-11看板侧涉及`stat_activity_detail_d`查询，需使用business_type、yn、activity_id或event_date组合索引降低全表扫描。
- TRD-2025-Q3-19 Spark3.4升级后，看板读取的离线统计结果需与升级前任务口径一致。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/capabilities.md#TRD-批次5-jpos-board` |
