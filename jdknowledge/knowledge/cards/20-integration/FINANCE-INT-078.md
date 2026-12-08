---
schema_version: 1
id: FINANCE-INT-078
type: integration
title: newadmin.jpos · capabilities · 能力…
domain: finance
tags:
- capabilities
- 能力地图候选
- finance
- newadmin.jpos:capabilities#能力地图候选
summary: 能力地图候选 - capability name：京豆运营后台活动/规则/过期配置 - primary repo： newadmin.jpos - domain： finance - source facts： applications/newadmin.jpos/system
  facts/responsibilit…
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/capabilities.md
  legacy_line: 25
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newadmin.jpos
  upstream: newadmin.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · capabilities · 能力…

## 定义
能力地图候选 - capability name：京豆运营后台活动/规则/过期配置 - primary repo： newadmin.jpos - domain： finance - source facts： applications/newadmin.jpos/system facts/responsibilit…

## 结构
#### 能力地图候选

- capability_name：京豆运营后台活动/规则/过期配置
- primary_repo：`newadmin.jpos`
- domain：`finance`
- source_facts：`applications/newadmin.jpos/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/capabilities.md#能力地图候选` |
