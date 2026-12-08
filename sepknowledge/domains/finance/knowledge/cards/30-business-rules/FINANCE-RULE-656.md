---
schema_version: 1
id: FINANCE-RULE-656
type: business-rule
title: thinking-factors · 积累方式
domain: finance
tags:
- thinking-factors
- 积累方式
- finance
- finance:thinking-factors.md#积累方式
summary: 积累方式
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#积累方式
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-factors.md#积累方式
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 295
  legacy_end_line: 297
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 积累方式
  conclusion: 积累方式
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 积累方式

## 定义
积累方式

## 结构
#### 积累方式

每次 PM 纠正"你怎么没问 XX"，就往对应类别加一行。每次用 `/extract-thinking` 从积分商城历史 PRD 提炼出新的好例子，回填对应因子的 💡示例位。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#积累方式` |
