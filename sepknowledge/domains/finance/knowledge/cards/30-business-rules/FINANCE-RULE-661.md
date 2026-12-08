---
schema_version: 1
id: FINANCE-RULE-661
type: business-rule
title: thinking-model-checklist · 决策类（推荐…
domain: finance
tags:
- thinking-model-checklist
- 决策类（推荐/资格判定/屏蔽/选优）
- finance
- finance:thinking-model-checklist.md#决策类（推荐/资格判定/屏蔽/选优）
summary: 决策类（推荐/资格判定/屏蔽/选优）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#决策类（推荐/资格判定/屏蔽/选优）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#决策类（推荐/资格判定/屏蔽/选优）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 50
  legacy_end_line: 56
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 决策类（推荐/资格判定/屏蔽/选优）
  conclusion: 决策类（推荐/资格判定/屏蔽/选优）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 决策类（推荐…

## 定义
决策类（推荐/资格判定/屏蔽/选优）

## 结构
##### 决策类（推荐/资格判定/屏蔽/选优）
| 等级 | 必要模式组合 |
|------|------------|
| A级 | M4完整 + M1/M2场景拆分 + M6四要素含并列 + M16无模糊复用 |
| B级 | M4有 + M6部分缺失 + M10/M11至少有叙事级表达 |
| C级 | M16模糊复用 + M4不完整 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#决策类（推荐/资格判定/屏蔽/选优）` |
