---
schema_version: 1
id: BOARD-INT-003
type: integration
title: jpos-board-frontend · capabilitie…（3）
domain: board
tags:
- capabilities
- 能力地图候选
- board
- jpos-board-frontend:capabilities#能力地图候选
summary: 能力地图候选 - capability name：京豆数据看板前端页面 - primary repo： jpos-board-frontend - domain： board - source facts： applications/jpos-board-frontend/system
  facts/responsib…
confidence: tentative
source_refs:
- applications/jpos-board-frontend/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board-frontend:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/jpos-board-frontend/system_facts/capabilities.md
  legacy_line: 17
  legacy_end_line: 22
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

# jpos-board-frontend · capabilitie…（3）

## 定义
能力地图候选 - capability name：京豆数据看板前端页面 - primary repo： jpos-board-frontend - domain： board - source facts： applications/jpos-board-frontend/system facts/responsib…

## 结构
#### 能力地图候选

- capability_name：京豆数据看板前端页面
- primary_repo：`jpos-board-frontend`
- domain：`board`
- source_facts：`applications/jpos-board-frontend/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board-frontend/system_facts/capabilities.md#能力地图候选` |
