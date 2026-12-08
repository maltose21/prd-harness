---
schema_version: 1
id: FINANCE-RULE-681
type: business-rule
title: thinking-model-grading · M12 显式声明…
domain: finance
tags:
- thinking-model-grading
- M12 显式声明不变
- finance
- finance:thinking-model-grading.md#M12 显式声明不变
summary: M12 显式声明不变
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M12 显式声明不变
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M12 显式声明不变
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 89
  legacy_end_line: 93
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M12 显式声明不变
  conclusion: M12 显式声明不变
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M12 显式声明…

## 定义
M12 显式声明不变

## 结构
#### M12 显式声明不变
- □ 主动声明了"本次不改"的模块/规则
- □ 不靠"没提就是不改"暗示
达标：2/2=✅ | 1/2=⚠️ | 0/2=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M12 显式声明不变` |
