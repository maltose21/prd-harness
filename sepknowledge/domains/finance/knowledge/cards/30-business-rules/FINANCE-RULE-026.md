---
schema_version: 1
id: FINANCE-RULE-026
type: business-rule
title: 库存扣减必须原子性（分片+预占）
domain: finance
tags:
- 库存扣减必须原子性
- 分片
- 预占
- 防止超卖
- 高并发场景下多个兑换请求同时扣减库存
- finance
- StockSliceService,
- finance-C3
summary: 库存操作必须通过分片缓存+预占机制保证原子性；防止超卖。高并发场景下多个兑换请求同时扣减库存
confidence: tentative
source_refs:
- domains/finance/knowledge/constitution.md#constitution
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-C3
  legacy_type: principle
  legacy_path: domains/finance/knowledge/constitution.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: StockSliceService,
  rule_type: principle
  trigger: constitution
  conclusion: 库存操作必须通过分片缓存+预占机制保证原子性；防止超卖。高并发场景下多个兑换请求同时扣减库存
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存扣减必须原子性（分片+预占）

## 定义
库存操作必须通过分片缓存+预占机制保证原子性；防止超卖。高并发场景下多个兑换请求同时扣减库存

## 结构
##### C3: 库存扣减必须原子性（分片+预占）
- **规则**：库存操作必须通过分片缓存+预占机制保证原子性
- **Why**：防止超卖。高并发场景下多个兑换请求同时扣减库存
- **来源**：[from:fin-point-mall代码] StockSliceService, isPreWareStock

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/constitution.md#constitution` |
