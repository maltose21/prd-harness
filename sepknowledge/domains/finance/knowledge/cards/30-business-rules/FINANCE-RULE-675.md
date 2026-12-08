---
schema_version: 1
id: FINANCE-RULE-675
type: business-rule
title: thinking-model-grading · M5 数值精确三…
domain: finance
tags:
- thinking-model-grading
- M5 数值精确三件套
- finance
- finance:thinking-model-grading.md#M5 数值精确三件套
summary: M5 数值精确三件套
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#M5 数值精确三件套
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#M5 数值精确三件套
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 41
  legacy_end_line: 47
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: M5 数值精确三件套
  conclusion: M5 数值精确三件套
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · M5 数值精确三…

## 定义
M5 数值精确三件套

## 结构
#### M5 数值精确三件套
- □ 有完整计算公式（每一步）
- □ 有取整规则（方向+精度）
- □ 有≥2个数字举例（正常值+边界值）
- □ 展示精度 vs 计算精度分别说明
达标：4/4=✅ | 3/4=⚠️ | ≤2/4=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#M5 数值精确三件套` |
