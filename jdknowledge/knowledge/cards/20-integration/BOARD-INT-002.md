---
schema_version: 1
id: BOARD-INT-002
type: integration
title: jpos-board-frontend · capabilitie…（2）
domain: board
tags:
- capabilities
- C1. 京豆看板页面展示与导出
- board
- jpos-board-frontend:capabilities#C1. 京豆看板页面展示与导出
summary: C1. 京豆看板页面展示与导出 - 业务说明：展示京豆用户、活动、业务和历史统计，并通过后端接口查询/下载。 - upstream： - 看板运营/分析用户 - downstream： - jpos-board HTTP 接口
  - 浏览器图表和表格组件
confidence: tentative
source_refs:
- applications/jpos-board-frontend/system_facts/capabilities.md#C1. 京豆看板页面展示与导出
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board-frontend:capabilities#C1. 京豆看板页面展示与导出
  legacy_type: section
  legacy_path: applications/jpos-board-frontend/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 16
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

# jpos-board-frontend · capabilitie…（2）

## 定义
C1. 京豆看板页面展示与导出 - 业务说明：展示京豆用户、活动、业务和历史统计，并通过后端接口查询/下载。 - upstream： - 看板运营/分析用户 - downstream： - jpos-board HTTP 接口 - 浏览器图表和表格组件

## 结构
##### C1. 京豆看板页面展示与导出

- 业务说明：展示京豆用户、活动、业务和历史统计，并通过后端接口查询/下载。
- upstream：
- 看板运营/分析用户
- downstream：
- jpos-board HTTP 接口
- 浏览器图表和表格组件

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board-frontend/system_facts/capabilities.md#C1. 京豆看板页面展示与导出` |
