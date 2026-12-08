---
schema_version: 1
id: FINANCE-RULE-687
type: business-rule
title: thinking-model-grading · COMP 补偿链…
domain: finance
tags:
- thinking-model-grading
- COMP 补偿链路（状态流转/消费写类）
- finance
- finance:thinking-model-grading.md#COMP 补偿链路（状态流转/消费写类）
summary: COMP 补偿链路（状态流转/消费写类）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#COMP 补偿链路（状态流转/消费写类）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#COMP 补偿链路（状态流转/消费写类）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 139
  legacy_end_line: 145
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: COMP 补偿链路（状态流转/消费写类）
  conclusion: COMP 补偿链路（状态流转/消费写类）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · COMP 补偿链…

## 定义
COMP 补偿链路（状态流转/消费写类）

## 结构
#### COMP 补偿链路（状态流转/消费写类）
- □ 每个失败点标明回滚哪些已执行步骤
- □ 补偿动作的执行顺序明确
- □ 补偿本身失败的二次兜底（重试/人工/告警）
- □ 补偿期间用户可见状态有说明
达标：3/4=✅ | 2/4=⚠️ | ≤1/4=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#COMP 补偿链路（状态流转/消费写类）` |
