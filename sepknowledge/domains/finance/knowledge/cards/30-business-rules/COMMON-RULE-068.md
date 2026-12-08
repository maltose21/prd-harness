---
schema_version: 1
id: COMMON-RULE-068
type: business-rule
title: 'prd-standard · L2-4: 隐式关联覆盖'
domain: common
tags:
- prd-standard
- 'L2-4: 隐式关联覆盖'
- common
- 'common:prd-standard.md#L2-4: 隐式关联覆盖'
summary: 'L2-4: 隐式关联覆盖'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L2-4: 隐式关联覆盖'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L2-4: 隐式关联覆盖'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 158
  legacy_end_line: 165
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L2-4: 隐式关联覆盖'
  conclusion: 'L2-4: 隐式关联覆盖'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L2-4: 隐式关联覆盖

## 定义
L2-4: 隐式关联覆盖

## 结构
##### L2-4: 隐式关联覆盖
- **规则**：domains/finance/knowledge/learned-rules.md 中的关联触发规则，相关概念在 PRD 中均有覆盖
- **验证方式**：扫描触发概念是否出现 + 关联概念是否覆盖
- **边界条件**：关联触发规则为 weak 置信度时降为提醒
- **不满足时**：降级 — 在 §7 添加关联提醒

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L2-4: 隐式关联覆盖` |
