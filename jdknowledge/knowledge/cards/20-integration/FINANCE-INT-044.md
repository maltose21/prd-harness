---
schema_version: 1
id: FINANCE-INT-044
type: integration
title: jingbean-core · capabilities · 能力…
domain: finance
tags:
- capabilities
- 能力地图候选
- finance
- jingbean-core:capabilities#能力地图候选
summary: 能力地图候选 - capability name：京豆核心账本余额与抵扣计算 - primary repo： jingbean-core - domain： finance - source facts： applications/jingbean-core/system
  facts/responsibilities…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/capabilities.md
  legacy_line: 28
  legacy_end_line: 33
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-core
  upstream: jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · capabilities · 能力…

## 定义
能力地图候选 - capability name：京豆核心账本余额与抵扣计算 - primary repo： jingbean-core - domain： finance - source facts： applications/jingbean-core/system facts/responsibilities…

## 结构
#### 能力地图候选

- capability_name：京豆核心账本余额与抵扣计算
- primary_repo：`jingbean-core`
- domain：`finance`
- source_facts：`applications/jingbean-core/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/capabilities.md#能力地图候选` |
