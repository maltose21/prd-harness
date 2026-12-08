---
schema_version: 1
id: FINANCE-RULE-708
type: business-rule
title: 'writer-step-checklist · Step 6: 标…'
domain: finance
tags:
- writer-step-checklist
- 'Step 6: 标不确定'
- finance
- 'finance:writer-step-checklist.md#Step 6: 标不确定'
summary: 'Step 6: 标不确定'
confidence: tentative
source_refs:
- 'domains/finance/knowledge/writer-step-checklist.md#Step 6: 标不确定'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'finance:writer-step-checklist.md#Step 6: 标不确定'
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 90
  legacy_end_line: 95
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'Step 6: 标不确定'
  conclusion: 'Step 6: 标不确定'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · Step 6: 标…

## 定义
Step 6: 标不确定

## 结构
#### Step 6: 标不确定
- □ 不确定点在规则正文内联标注⚠️（M14）
- □ 含当前假设+假设不成立的影响+@确认人
- □ §7 待确认汇总是索引，正文就地标注是第一来源
- □ 涉及新老架构职责划分的，用 `🏗️ 架构决策` 标记

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#Step 6: 标不确定` |
