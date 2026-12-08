---
schema_version: 1
id: FINANCE-RULE-567
type: business-rule
title: requirement-type-spines · 六、维护
domain: finance
tags:
- requirement-type-spines
- 六、维护
- finance
- finance:requirement-type-spines.md#六、维护
summary: 六、维护
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#六、维护
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#六、维护
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 253
  legacy_end_line: 254
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 六、维护
  conclusion: 六、维护
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 六、维护

## 定义
六、维护

## 结构
#### 六、维护
PM 每纠正一次"这类需求你没想到 XX"，回到对应类型的 Step 2-3 骨架加一条。新需求类型出现时先判能否归入 4 主类，不能再开新类。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#六、维护` |
