---
schema_version: 1
id: COMMON-INT-002
type: integration
title: 'prd-standard · L1-3: 依赖可达性'
domain: common
tags:
- prd-standard
- 'L1-3: 依赖可达性'
- common
- 'common:prd-standard.md#L1-3: 依赖可达性'
summary: 'L1-3: 依赖可达性'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-3: 依赖可达性'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-3: 依赖可达性'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 77
  legacy_end_line: 82
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-3: 依赖可达性

## 定义
L1-3: 依赖可达性

## 结构
##### L1-3: 依赖可达性
- **规则**：PRD 中声明的上下游依赖，在 Core 架构层可找到对应关系
- **验证方式**：Reviewer 对照 domains/finance/knowledge/architecture/cross-calls.md 和 domains/finance/knowledge/architecture/capability-map.md 验证
- **边界条件**：新建系统/新接口标记 `[待研发确认]` 算通过
- **不满足时**：降级 — 标记 `🔧 待产研讨论`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-3: 依赖可达性` |
