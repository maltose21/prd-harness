---
schema_version: 1
id: SEP-INT-029
type: integration
title: jposMiddleware · capabilities · 能…
domain: sep
tags:
- capabilities
- 能力地图候选
- sep
- jposMiddleware:capabilities#能力地图候选
summary: 能力地图候选 - capability name：JPOS 中间层京豆/积分适配 - primary repo： jposMiddleware - domain： sep - source facts： applications/jposMiddleware/system
  facts/responsibilities…
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jposMiddleware:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/capabilities.md
  legacy_line: 18
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jposMiddleware
  upstream: jposMiddleware
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · capabilities · 能…

## 定义
能力地图候选 - capability name：JPOS 中间层京豆/积分适配 - primary repo： jposMiddleware - domain： sep - source facts： applications/jposMiddleware/system facts/responsibilities…

## 结构
#### 能力地图候选

- capability_name：JPOS 中间层京豆/积分适配
- primary_repo：`jposMiddleware`
- domain：`sep`
- source_facts：`applications/jposMiddleware/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/capabilities.md#能力地图候选` |
