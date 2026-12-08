---
schema_version: 1
id: FINANCE-RULE-673
type: business-rule
title: thinking-model-grading · M4 反向穷举
domain: finance
tags:
- thinking-model-grading
- M4 反向穷举
- finance
- finance:thinking-model-grading.md#M4 反向穷举
summary: M4 反向穷举
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M4 反向穷举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M4 反向穷举
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 28
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M4 反向穷举
  conclusion: M4 反向穷举
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M4 反向穷举

## 定义
M4 反向穷举

## 结构
#### M4 反向穷举
- □ 有独立的"不执行条件"section（非散落正文）
- □ 按≥2个维度分类（用户/商品/积分/状态）
- □ 每条条件独立成行
- □ 条件间逻辑关系（OR/AND）有标注
达标：3/4=✅ | 2/4=⚠️ | ≤1/4=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M4 反向穷举` |
