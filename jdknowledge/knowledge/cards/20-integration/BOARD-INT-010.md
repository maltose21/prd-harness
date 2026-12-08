---
schema_version: 1
id: BOARD-INT-010
type: integration
title: jpos-board · capabilities · C1. 京…
domain: board
tags:
- capabilities
- C1. 京豆看板统计查询
- board
- jpos-board:capabilities#C1. 京豆看板统计查询
summary: C1. 京豆看板统计查询 - 业务说明：为看板前端提供活动、用户、业务、实时和告警统计的分页/合计/趋势查询。 - upstream： - jpos-board-frontend 页面 - downstream： - 统计库
  - jingbean-data-work 统计数据 - 用户/活动服务
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/capabilities.md#C1. 京豆看板统计查询
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board:capabilities#C1. 京豆看板统计查询
  legacy_type: section
  legacy_path: applications/jpos-board/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jpos-board
  upstream: jpos-board
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jpos-board · capabilities · C1. 京…

## 定义
C1. 京豆看板统计查询 - 业务说明：为看板前端提供活动、用户、业务、实时和告警统计的分页/合计/趋势查询。 - upstream： - jpos-board-frontend 页面 - downstream： - 统计库 - jingbean-data-work 统计数据 - 用户/活动服务

## 结构
##### C1. 京豆看板统计查询

- 业务说明：为看板前端提供活动、用户、业务、实时和告警统计的分页/合计/趋势查询。
- upstream：
- jpos-board-frontend 页面
- downstream：
- 统计库
- jingbean-data-work 统计数据
- 用户/活动服务

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/capabilities.md#C1. 京豆看板统计查询` |
