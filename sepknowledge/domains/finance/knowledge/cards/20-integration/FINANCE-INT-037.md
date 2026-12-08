---
schema_version: 1
id: FINANCE-INT-037
type: integration
title: system-overview · 外部系统依赖
domain: finance
tags:
- system-overview
- 外部系统依赖
- finance
- finance:system-overview.md#外部系统依赖
summary: 外部系统依赖
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#外部系统依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#外部系统依赖
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 132
  legacy_end_line: 135
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 外部系统依赖

## 定义
外部系统依赖

## 结构
#### 外部系统依赖

> [from:domains/finance/knowledge/architecture/cross-calls.md + codegraph 分析]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#外部系统依赖` |
