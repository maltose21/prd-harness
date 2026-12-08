---
schema_version: 1
id: FINANCE-INT-016
type: integration
title: jifen-soa · capabilities · 能力地图候选
domain: finance
tags:
- capabilities
- 能力地图候选
- finance
- jifen-soa:capabilities#能力地图候选
summary: 能力地图候选 - capability name：京豆基础账户与通用发扣退查服务 - primary repo： jifen-soa - domain： finance - source facts： applications/jifen-soa/system
  facts/responsibilities.md 、…
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/capabilities.md#能力地图候选
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:capabilities#能力地图候选
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/capabilities.md
  legacy_line: 30
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · capabilities · 能力地图候选

## 定义
能力地图候选 - capability name：京豆基础账户与通用发扣退查服务 - primary repo： jifen-soa - domain： finance - source facts： applications/jifen-soa/system facts/responsibilities.md 、…

## 结构
#### 能力地图候选

- capability_name：京豆基础账户与通用发扣退查服务
- primary_repo：`jifen-soa`
- domain：`finance`
- source_facts：`applications/jifen-soa/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/capabilities.md#能力地图候选` |
