---
schema_version: 1
id: SHOPPINGBEANS-INT-004
type: integration
title: admin.shoppingbeans.jd.local · ca…（4）
domain: shoppingbeans
tags:
- capabilities
- 能力地图候选
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#能力地图候选
summary: 能力地图候选 - capability name：购物返豆/商业化积分后台与任务 - primary repo： admin.shoppingbeans.jd.local - domain： shoppingbeans - source
  facts： applications/admin.shoppingbeans.…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 28
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · ca…（4）

## 定义
能力地图候选 - capability name：购物返豆/商业化积分后台与任务 - primary repo： admin.shoppingbeans.jd.local - domain： shoppingbeans - source facts： applications/admin.shoppingbeans.…

## 结构
#### 能力地图候选

- capability_name：购物返豆/商业化积分后台与任务
- primary_repo：`admin.shoppingbeans.jd.local`
- domain：`shoppingbeans`
- source_facts：`applications/admin.shoppingbeans.jd.local/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#能力地图候选` |
