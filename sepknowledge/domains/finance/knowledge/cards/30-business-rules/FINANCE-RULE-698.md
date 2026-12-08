---
schema_version: 1
id: FINANCE-RULE-698
type: business-rule
title: 'writer-step-checklist · Step 0: 定…'
domain: finance
tags:
- writer-step-checklist
- 'Step 0: 定边界'
- finance
- 'finance:writer-step-checklist.md#Step 0: 定边界'
summary: 'Step 0: 定边界'
confidence: tentative
source_refs:
- 'domains/finance/knowledge/writer-step-checklist.md#Step 0: 定边界'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'finance:writer-step-checklist.md#Step 0: 定边界'
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 14
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'Step 0: 定边界'
  conclusion: 'Step 0: 定边界'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · Step 0: 定…

## 定义
Step 0: 定边界

## 结构
#### Step 0: 定边界
- □ 声明了"本次不改"的模块/规则（M12）
- □ 声明了"不做什么"（M13），被否决方案用删除线保留
- □ 就地标注了不确定的决策点（M14），含@确认人+假设

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#Step 0: 定边界` |
