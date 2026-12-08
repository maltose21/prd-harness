---
schema_version: 1
id: FINANCE-RULE-679
type: business-rule
title: thinking-model-grading · M9 职责归属
domain: finance
tags:
- thinking-model-grading
- M9 职责归属
- finance
- finance:thinking-model-grading.md#M9 职责归属
summary: M9 职责归属
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M9 职责归属
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M9 职责归属
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 71
  legacy_end_line: 76
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M9 职责归属
  conclusion: M9 职责归属
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M9 职责归属

## 定义
M9 职责归属

## 结构
#### M9 职责归属
- □ 每条规则标注了执行系统（含 jd-sep/fin-point-mall 归属）
- □ 返回字段标注了来源系统
- □ 有职责分工表（非纯叙事）
达标：3/3=✅ | 2/3=⚠️ | ≤1/3=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M9 职责归属` |
