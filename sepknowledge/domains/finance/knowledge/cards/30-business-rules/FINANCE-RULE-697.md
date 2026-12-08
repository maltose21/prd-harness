---
schema_version: 1
id: FINANCE-RULE-697
type: business-rule
title: writer-step-checklist · Step 0 前置…
domain: finance
tags:
- writer-step-checklist
- 'Step 0 前置: 判需求类型'
- finance
- 'finance:writer-step-checklist.md#Step 0 前置: 判需求类型'
summary: 'Step 0 前置: 判需求类型'
confidence: tentative
source_refs:
- 'domains/finance/knowledge/writer-step-checklist.md#Step 0 前置: 判需求类型'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'finance:writer-step-checklist.md#Step 0 前置: 判需求类型'
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 9
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'Step 0 前置: 判需求类型'
  conclusion: 'Step 0 前置: 判需求类型'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · Step 0 前置…

## 定义
Step 0 前置: 判需求类型

## 结构
#### Step 0 前置: 判需求类型
- □ 本功能点核心动作 → 主类型（决策/状态流转/消费写/展示聚合）
- □ 变更性质 → overlay（新增能力/迁移分工/策略变更）
- □ 判不准 → 默认决策类 + 标 ⚠️ 待确认类型

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#Step 0 前置: 判需求类型` |
