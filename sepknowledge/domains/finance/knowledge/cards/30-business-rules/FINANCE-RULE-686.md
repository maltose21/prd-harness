---
schema_version: 1
id: FINANCE-RULE-686
type: business-rule
title: thinking-model-grading · SM 状态机完整…
domain: finance
tags:
- thinking-model-grading
- SM 状态机完整性（状态流转类）
- finance
- finance:thinking-model-grading.md#SM 状态机完整性（状态流转类）
summary: SM 状态机完整性（状态流转类）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#SM 状态机完整性（状态流转类）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#SM 状态机完整性（状态流转类）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 130
  legacy_end_line: 138
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: SM 状态机完整性（状态流转类）
  conclusion: SM 状态机完整性（状态流转类）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · SM 状态机完整…

## 定义
SM 状态机完整性（状态流转类）

## 结构
#### SM 状态机完整性（状态流转类）
- □ 所有状态枚举完整（含中间态，不只首尾）
- □ 每个状态的合法转移关系明确
- □ 无悬空中间态（不存在"进得去出不来"的状态）
- □ 终态定义清楚（哪些是终态）
- □ 终态后异常的恢复路径有说明（如"兑换成功"后履约未完成怎么补）
- □ **失败非对称路由（SM4）：每个失败点按"前置已提交哪些副作用"决定干净终态vs补偿终态**
达标：5/6=✅ | 4/6=⚠️ | ≤3/6=❌（缺"无悬空中间态"或"SM4失败路由"天花板为⚠️——订单卡死/资产悬挂风险）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#SM 状态机完整性（状态流转类）` |
