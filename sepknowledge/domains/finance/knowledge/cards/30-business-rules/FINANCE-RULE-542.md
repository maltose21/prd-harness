---
schema_version: 1
id: FINANCE-RULE-542
type: business-rule
title: product-scope · 做什么
domain: finance
tags:
- product-scope
- 做什么
- finance
- finance:product-scope.md#做什么
summary: 做什么
confidence: tentative
source_refs:
- domains/finance/knowledge/product-scope.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:product-scope.md#做什么
  legacy_type: section
  legacy_path: domains/finance/knowledge/product-scope.md
  legacy_line: 6
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 做什么
  conclusion: 做什么
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# product-scope · 做什么

## 定义
做什么

## 结构
#### 做什么

- 承载积分兑换的全流程（下单→扣积分→扣库存→发放商品→物流履约）
- 管理兑换商品（30+种商品类型，覆盖实物/虚拟/优惠券/权益/京豆等）
- 管理兑换活动（活动创建/配置/上下架/状态管理）
- 管理商铺（入驻/商品管理/订单管理/数据统计）
- 对接多积分渠道（HTTP/JSF方式对接各业务线积分系统）
- 支持SaaS多租户（通过PaaS扩展点支持不同业务线定制）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/product-scope.md#做什么` |
