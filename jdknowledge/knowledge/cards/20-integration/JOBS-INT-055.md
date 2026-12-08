---
schema_version: 1
id: JOBS-INT-055
type: integration
title: points-expire · capabilities · 能力…
domain: jobs
tags:
- capabilities
- 能力地图候选
- jobs
- points-expire:capabilities#能力地图候选
summary: 能力地图候选 - capability name：普通豆过期扣减与过期查询通知 - primary repo： points-expire - domain： jobs - source facts： applications/points-expire/system
  facts/responsibilities.m…
confidence: tentative
source_refs:
- applications/points-expire/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/capabilities.md
  legacy_line: 28
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: points-expire
  upstream: points-expire
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# points-expire · capabilities · 能力…

## 定义
能力地图候选 - capability name：普通豆过期扣减与过期查询通知 - primary repo： points-expire - domain： jobs - source facts： applications/points-expire/system facts/responsibilities.m…

## 结构
#### 能力地图候选

- capability_name：普通豆过期扣减与过期查询通知
- primary_repo：`points-expire`
- domain：`jobs`
- source_facts：`applications/points-expire/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/capabilities.md#能力地图候选` |
