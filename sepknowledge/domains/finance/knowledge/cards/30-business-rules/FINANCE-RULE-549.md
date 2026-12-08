---
schema_version: 1
id: FINANCE-RULE-549
type: business-rule
title: requirement-analysis-spines · 三、进…
domain: finance
tags:
- requirement-analysis-spines
- 三、进化飞轮（破坏半径的校准来源）
- finance
- finance:requirement-analysis-spines.md#三、进化飞轮（破坏半径的校准来源）
summary: 三、进化飞轮（破坏半径的校准来源）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#三、进化飞轮（破坏半径的校准来源）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-analysis-spines.md#三、进化飞轮（破坏半径的校准来源）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 44
  legacy_end_line: 49
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、进化飞轮（破坏半径的校准来源）
  conclusion: 三、进化飞轮（破坏半径的校准来源）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-analysis-spines · 三、进…

## 定义
三、进化飞轮（破坏半径的校准来源）

## 结构
#### 三、进化飞轮（破坏半径的校准来源）

PM 持续提供真实会议纪要/PRD → `/extract-thinking` 提取"问题在哪个环节暴露、推翻了什么" → 沉淀为本库新条目 / 校准破坏半径★。与 learned-rules 飞轮同构。**破坏半径的客观化就靠这个飞轮的"环-暴露"数据**——数据攒够前，★ 是人工预估。

新条目门槛：≥2 份真实纪要独立出现，或 PM 明确指示。新失效模式先判能否归入现有 9 条；不能再开新条。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-analysis-spines.md#三、进化飞轮（破坏半径的校准来源）` |
