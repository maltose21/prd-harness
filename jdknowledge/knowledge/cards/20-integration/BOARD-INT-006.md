---
schema_version: 1
id: BOARD-INT-006
type: integration
title: jpos-board-frontend · responsibil…
domain: board
tags:
- responsibilities
- 做什么
- board
- jpos-board-frontend:responsibilities#做什么
summary: 做什么 - 提供京豆看板 HTML/JS 页面，包括用户京豆明细、用户持豆、用户收支、活动收支、历史数据和首页图表。 - 通过 serviceDomain 调用 jpos-board 后端分页、导出和趋势接口。 - 提供时间筛选、事业部/业务分类筛选、表格下载和图表渲染。
confidence: tentative
source_refs:
- applications/jpos-board-frontend/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board-frontend:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jpos-board-frontend/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jpos-board-frontend
  upstream: jpos-board-frontend
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jpos-board-frontend · responsibil…

## 定义
做什么 - 提供京豆看板 HTML/JS 页面，包括用户京豆明细、用户持豆、用户收支、活动收支、历史数据和首页图表。 - 通过 serviceDomain 调用 jpos-board 后端分页、导出和趋势接口。 - 提供时间筛选、事业部/业务分类筛选、表格下载和图表渲染。

## 结构
#### 做什么

- 提供京豆看板 HTML/JS 页面，包括用户京豆明细、用户持豆、用户收支、活动收支、历史数据和首页图表。
- 通过 serviceDomain 调用 jpos-board 后端分页、导出和趋势接口。
- 提供时间筛选、事业部/业务分类筛选、表格下载和图表渲染。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board-frontend/system_facts/responsibilities.md#做什么` |
