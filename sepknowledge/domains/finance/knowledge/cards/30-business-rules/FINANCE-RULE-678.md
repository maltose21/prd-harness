---
schema_version: 1
id: FINANCE-RULE-678
type: business-rule
title: thinking-model-grading · M8 新旧对照表
domain: finance
tags:
- thinking-model-grading
- M8 新旧对照表
- finance
- finance:thinking-model-grading.md#M8 新旧对照表
summary: M8 新旧对照表
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M8 新旧对照表
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M8 新旧对照表
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 64
  legacy_end_line: 70
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M8 新旧对照表
  conclusion: M8 新旧对照表
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M8 新旧对照表

## 定义
M8 新旧对照表

## 结构
#### M8 新旧对照表
- □ 现有规则完整复述（非"现有不变"）
- □ "现有|新规则"两列对照
- □ **共存/替代/AB关系有标注（硬性项）**
- □ 触发条件差异有说明
达标：4/4=✅ | 3/4=⚠️（含共存/替代）| 缺共存/替代=最高⚠️ | ≤2/4=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M8 新旧对照表` |
