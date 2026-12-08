---
schema_version: 1
id: JOBS-INT-023
type: integration
title: jingbean.dataBack.worker · capabi…
domain: jobs
tags:
- capabilities
- 对外能力清单
- jobs
- jingbean.dataBack.worker:capabilities#对外能力清单
summary: 对外能力清单
confidence: tentative
source_refs:
- applications/jingbean.dataBack.worker/system_facts/capabilities.md#对外能力清单
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean.dataBack.worker:capabilities#对外能力清单
  legacy_type: section
  legacy_path: applications/jingbean.dataBack.worker/system_facts/capabilities.md
  legacy_line: 5
  legacy_end_line: 6
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean.dataBack.worker
  upstream: jingbean.dataBack.worker
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean.dataBack.worker · capabi…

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
| 原始来源 | `applications/jingbean.dataBack.worker/system_facts/capabilities.md#对外能力清单` |
