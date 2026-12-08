---
schema_version: 1
id: FINANCE-RULE-543
type: business-rule
title: product-scope · 不做什么
domain: finance
tags:
- product-scope
- 不做什么
- finance
- finance:product-scope.md#不做什么
summary: 不做什么
confidence: tentative
source_refs:
- domains/finance/knowledge/product-scope.md#不做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:product-scope.md#不做什么
  legacy_type: section
  legacy_path: domains/finance/knowledge/product-scope.md
  legacy_line: 15
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 不做什么
  conclusion: 不做什么
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# product-scope · 不做什么

## 定义
不做什么

## 结构
#### 不做什么

- 不管理积分本身（积分的发放/余额/过期由各业务线的积分系统管理）
- 不做支付系统（支付由京东支付平台处理，积分商城只生成支付链接）
- 不做物流系统（物流由ERP/京东物流处理，积分商城只记录状态）
- 不做商品采购（商品由供应商/VOP/权益中心提供）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/product-scope.md#不做什么` |
