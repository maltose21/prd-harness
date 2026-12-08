---
schema_version: 1
id: COMMON-RULE-059
type: business-rule
title: 'prd-standard · L1-4: 宪法合规'
domain: common
tags:
- prd-standard
- 'L1-4: 宪法合规'
- common
- 'common:prd-standard.md#L1-4: 宪法合规'
summary: 'L1-4: 宪法合规'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-4: 宪法合规'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-4: 宪法合规'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 83
  legacy_end_line: 88
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L1-4: 宪法合规'
  conclusion: 'L1-4: 宪法合规'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-4: 宪法合规

## 定义
L1-4: 宪法合规

## 结构
##### L1-4: 宪法合规
- **规则**：PRD 方案不违反 domains/finance/knowledge/constitution.md 中的任何原则
- **验证方式**：Reviewer 逐条对照 C1-C4
- **边界条件**：无
- **不满足时**：返回 Writer 修改方案（不可降级，L1 阻塞项）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-4: 宪法合规` |
