---
schema_version: 1
id: FINANCE-RULE-677
type: business-rule
title: thinking-model-grading · M7 条件分支树
domain: finance
tags:
- thinking-model-grading
- M7 条件分支树
- finance
- finance:thinking-model-grading.md#M7 条件分支树
summary: M7 条件分支树
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M7 条件分支树
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M7 条件分支树
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 56
  legacy_end_line: 63
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M7 条件分支树
  conclusion: M7 条件分支树
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M7 条件分支树

## 定义
M7 条件分支树

## 结构
#### M7 条件分支树
- □ 分群维度显式列出
- □ 所有分支组合穷尽（无悬空 if）
- □ 区间用数学符号（如[5,50)）
- □ 边界值有举例
- □ "超出所有区间"有显式兜底
达标：4/5=✅ | 3/5=⚠️ | ≤2/5=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M7 条件分支树` |
