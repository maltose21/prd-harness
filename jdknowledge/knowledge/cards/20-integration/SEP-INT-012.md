---
schema_version: 1
id: SEP-INT-012
type: integration
title: jd-sep · capabilities · 能力地图候选
domain: sep
tags:
- capabilities
- 能力地图候选
- sep
- jd-sep:capabilities#能力地图候选
summary: 能力地图候选 - capability name：积分商城老架构兑换/活动商品/积分操作 - primary repo： jd-sep - domain： sep - source facts： applications/jd-sep/system
  facts/responsibilities.md 、 busine…
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/capabilities.md
  legacy_line: 28
  legacy_end_line: 33
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · capabilities · 能力地图候选

## 定义
能力地图候选 - capability name：积分商城老架构兑换/活动商品/积分操作 - primary repo： jd-sep - domain： sep - source facts： applications/jd-sep/system facts/responsibilities.md 、 busine…

## 结构
#### 能力地图候选

- capability_name：积分商城老架构兑换/活动商品/积分操作
- primary_repo：`jd-sep`
- domain：`sep`
- source_facts：`applications/jd-sep/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/capabilities.md#能力地图候选` |
