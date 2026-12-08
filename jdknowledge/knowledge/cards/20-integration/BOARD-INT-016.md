---
schema_version: 1
id: BOARD-INT-016
type: integration
title: jpos-board · responsibilities · 做…
domain: board
tags:
- responsibilities
- 做什么
- board
- jpos-board:responsibilities#做什么
summary: 做什么 - 提供京豆数据看板后端接口，包括活动收支、活动状态、实时数据、用户活跃、用户持豆和业务统计。 - 支持分页明细、近 7 天趋势、合计数据和余额不足告警记录查询。 - 面向 jpos-board-frontend 页面提供统计数据。
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jpos-board/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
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

# jpos-board · responsibilities · 做…

## 定义
做什么 - 提供京豆数据看板后端接口，包括活动收支、活动状态、实时数据、用户活跃、用户持豆和业务统计。 - 支持分页明细、近 7 天趋势、合计数据和余额不足告警记录查询。 - 面向 jpos-board-frontend 页面提供统计数据。

## 结构
#### 做什么

- 提供京豆数据看板后端接口，包括活动收支、活动状态、实时数据、用户活跃、用户持豆和业务统计。
- 支持分页明细、近 7 天趋势、合计数据和余额不足告警记录查询。
- 面向 jpos-board-frontend 页面提供统计数据。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/responsibilities.md#做什么` |
