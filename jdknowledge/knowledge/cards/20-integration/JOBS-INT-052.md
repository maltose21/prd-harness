---
schema_version: 1
id: JOBS-INT-052
type: integration
title: points-expire · capabilities · 对外…
domain: jobs
tags:
- capabilities
- 对外能力清单
- jobs
- points-expire:capabilities#对外能力清单
summary: 对外能力清单
confidence: tentative
source_refs:
- applications/points-expire/system_facts/capabilities.md#对外能力清单
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:capabilities#对外能力清单
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/capabilities.md
  legacy_line: 5
  legacy_end_line: 6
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

# points-expire · capabilities · 对外…

## 定义
对外能力清单

## 结构
#### 对外能力清单

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/capabilities.md#对外能力清单` |
