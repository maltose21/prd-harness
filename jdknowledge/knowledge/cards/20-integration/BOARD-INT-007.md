---
schema_version: 1
id: BOARD-INT-007
type: integration
title: jpos-board-frontend · responsibil…（2）
domain: board
tags:
- responsibilities
- 不做什么
- board
- jpos-board-frontend:responsibilities#不做什么
summary: 不做什么 - 不计算后端统计口径。 - 不直接调用账本扣减或发放能力。 - 不承接运营后台配置。
confidence: tentative
source_refs:
- applications/jpos-board-frontend/system_facts/responsibilities.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos-board-frontend:responsibilities#不做什么
  legacy_type: section
  legacy_path: applications/jpos-board-frontend/system_facts/responsibilities.md
  legacy_line: 11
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

# jpos-board-frontend · responsibil…（2）

## 定义
不做什么 - 不计算后端统计口径。 - 不直接调用账本扣减或发放能力。 - 不承接运营后台配置。

## 结构
#### 不做什么

- 不计算后端统计口径。
- 不直接调用账本扣减或发放能力。
- 不承接运营后台配置。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board-frontend/system_facts/responsibilities.md#不做什么` |
