---
schema_version: 1
id: FINANCE-RULE-660
type: business-rule
title: thinking-model-checklist · 颗粒度等级判…
domain: finance
tags:
- thinking-model-checklist
- 颗粒度等级判定（按需求类型路由）
- finance
- finance:thinking-model-checklist.md#颗粒度等级判定（按需求类型路由）
summary: 颗粒度等级判定（按需求类型路由）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#颗粒度等级判定（按需求类型路由）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#颗粒度等级判定（按需求类型路由）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 46
  legacy_end_line: 49
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 颗粒度等级判定（按需求类型路由）
  conclusion: 颗粒度等级判定（按需求类型路由）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 颗粒度等级判…

## 定义
颗粒度等级判定（按需求类型路由）

## 结构
#### 颗粒度等级判定（按需求类型路由）

> ⚠️ **A 级锚点单一真相源 = `requirement-type-spines.md §四`**。下表各类型的 **A 级必须逐字镜像 spines §四**（改 A 级锚点只改 spines §四，本表跟随同步）；本表的增值是 **B 级中间档的判定细则**（spines §四 只有 A/C 两档）。轴2 overlay（新增能力/迁移分工/策略变更）叠加在末尾。类型行必须与 spines §四 的 7 行一一对应，不多不少。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#颗粒度等级判定（按需求类型路由）` |
