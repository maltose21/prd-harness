---
schema_version: 1
id: BOARD-INT-005
type: integration
title: jpos-board-frontend · events · 发送…
domain: board
tags:
- events
- 发送/后续触发
- board
- jpos-board-frontend:events#发送/后续触发
summary: 发送/后续触发 - 发起 serviceDomain 下的 queryByPage/excel 等 HTTP 请求。
confidence: tentative
source_refs:
- applications/jpos-board-frontend/system_facts/events.md#发送/后续触发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board-frontend:events#发送/后续触发
  legacy_type: section
  legacy_path: applications/jpos-board-frontend/system_facts/events.md
  legacy_line: 9
  legacy_end_line: 11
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

# jpos-board-frontend · events · 发送…

## 定义
发送/后续触发 - 发起 serviceDomain 下的 queryByPage/excel 等 HTTP 请求。

## 结构
#### 发送/后续触发

- 发起 serviceDomain 下的 queryByPage/excel 等 HTTP 请求。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board-frontend/system_facts/events.md#发送/后续触发` |
