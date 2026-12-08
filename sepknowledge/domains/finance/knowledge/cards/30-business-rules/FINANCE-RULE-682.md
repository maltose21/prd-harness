---
schema_version: 1
id: FINANCE-RULE-682
type: business-rule
title: thinking-model-grading · M13 显式划界…
domain: finance
tags:
- thinking-model-grading
- M13 显式划界不做什么
- finance
- finance:thinking-model-grading.md#M13 显式划界不做什么
summary: M13 显式划界不做什么
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M13 显式划界不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M13 显式划界不做什么
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 94
  legacy_end_line: 98
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M13 显式划界不做什么
  conclusion: M13 显式划界不做什么
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M13 显式划界…

## 定义
M13 显式划界不做什么

## 结构
#### M13 显式划界不做什么
- □ 有否定句显式划界
- □ 被否决方案用删除线保留
达标：2/2=✅ | 1/2=⚠️ | 0/2=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M13 显式划界不做什么` |
