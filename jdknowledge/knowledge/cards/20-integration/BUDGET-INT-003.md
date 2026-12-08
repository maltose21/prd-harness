---
schema_version: 1
id: BUDGET-INT-003
type: integration
title: jingbean erp · capabilities · 能力地…
domain: budget
tags:
- capabilities
- 能力地图候选
- budget
- jingbean_erp:capabilities#能力地图候选
summary: 能力地图候选 - capability name：京豆活动预算/业务账户与财务同步 - primary repo： jingbean erp - domain： budget - source facts： applications/jingbean
  erp/system facts/responsibilities…
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean_erp:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/capabilities.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean_erp
  upstream: jingbean_erp
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · capabilities · 能力地…

## 定义
能力地图候选 - capability name：京豆活动预算/业务账户与财务同步 - primary repo： jingbean erp - domain： budget - source facts： applications/jingbean erp/system facts/responsibilities…

## 结构
#### 能力地图候选

- capability_name：京豆活动预算/业务账户与财务同步
- primary_repo：`jingbean_erp`
- domain：`budget`
- source_facts：`applications/jingbean_erp/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/capabilities.md#能力地图候选` |
