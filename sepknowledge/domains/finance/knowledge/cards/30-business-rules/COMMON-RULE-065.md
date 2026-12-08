---
schema_version: 1
id: COMMON-RULE-065
type: business-rule
title: 'prd-standard · L2-1: 数据流自洽'
domain: common
tags:
- prd-standard
- 'L2-1: 数据流自洽'
- common
- 'common:prd-standard.md#L2-1: 数据流自洽'
summary: 'L2-1: 数据流自洽'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L2-1: 数据流自洽'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L2-1: 数据流自洽'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 140
  legacy_end_line: 145
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L2-1: 数据流自洽'
  conclusion: 'L2-1: 数据流自洽'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L2-1: 数据流自洽

## 定义
L2-1: 数据流自洽

## 结构
##### L2-1: 数据流自洽
- **规则**：功能点 A 的输出在功能点 B 被引用时，字段名/含义一致
- **验证方式**：Reviewer 检查跨功能点数据引用
- **边界条件**：跨模块数据流标记为外部依赖的不算
- **不满足时**：降级 — 标记 `[⚠️ 数据流待确认]`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L2-1: 数据流自洽` |
