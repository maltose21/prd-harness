---
schema_version: 1
id: FINANCE-RULE-541
type: business-rule
title: product-scope
domain: finance
tags:
- product-scope
- 积分商城
- 产品定位
- 来源
- 产品定义
- 记录系统做什么
- 不做什么
- 历史产品决策
summary: 积分商城 — 产品定位 来源：产品定义。记录系统做什么/不做什么/历史产品决策。 沉淀方式：PM 口述 + PRD 确认。更新需 PM 确认。
confidence: tentative
source_refs:
- domains/finance/knowledge/product-scope.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:product-scope.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/product-scope.md
  legacy_line: 1
  legacy_end_line: 5
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 积分商城 — 产品定位 来源：产品定义。记录系统做什么/不做什么/历史产品决策。 沉淀方式：PM 口述 + PRD 确认。更新需 PM 确认。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# product-scope

## 定义
积分商城 — 产品定位 来源：产品定义。记录系统做什么/不做什么/历史产品决策。 沉淀方式：PM 口述 + PRD 确认。更新需 PM 确认。

## 结构
### 积分商城 — 产品定位

> 来源：产品定义。记录系统做什么/不做什么/历史产品决策。
> 沉淀方式：PM 口述 + PRD 确认。更新需 PM 确认。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/product-scope.md#文件引言` |
