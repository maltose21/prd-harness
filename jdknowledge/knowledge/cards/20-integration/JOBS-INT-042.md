---
schema_version: 1
id: JOBS-INT-042
type: integration
title: newsoa.jpos · capabilities · 能力地图…
domain: jobs
tags:
- capabilities
- 能力地图候选
- jobs
- newsoa.jpos:capabilities#能力地图候选
summary: 能力地图候选 - capability name：JPOS SOA 发扣退与过期查询任务 - primary repo： newsoa.jpos - domain： jobs - source facts： applications/newsoa.jpos/system
  facts/responsibilities.…
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/capabilities.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newsoa.jpos
  upstream: newsoa.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · capabilities · 能力地图…

## 定义
能力地图候选 - capability name：JPOS SOA 发扣退与过期查询任务 - primary repo： newsoa.jpos - domain： jobs - source facts： applications/newsoa.jpos/system facts/responsibilities.…

## 结构
#### 能力地图候选

- capability_name：JPOS SOA 发扣退与过期查询任务
- primary_repo：`newsoa.jpos`
- domain：`jobs`
- source_facts：`applications/newsoa.jpos/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/capabilities.md#能力地图候选` |
