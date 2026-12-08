---
schema_version: 1
id: FINANCE-RULE-676
type: business-rule
title: thinking-model-grading · M6 选取四要素
domain: finance
tags:
- thinking-model-grading
- M6 选取四要素
- finance
- finance:thinking-model-grading.md#M6 选取四要素
summary: M6 选取四要素
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M6 选取四要素
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M6 选取四要素
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 48
  legacy_end_line: 55
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M6 选取四要素
  conclusion: M6 选取四要素
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M6 选取四要素

## 定义
M6 选取四要素

## 结构
#### M6 选取四要素
- □ 比什么（字段）明确
- □ 向哪个方向明确
- □ **并列处理有说明（硬性项：缺此项天花板为⚠️）**
- □ 无满足条件处理有说明
- □ 选取变体类型标明（比较型/级联降级型）
达标：5/5=✅ | 4/5=⚠️（含并列）| 缺并列=最高⚠️ | ≤3/5=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M6 选取四要素` |
