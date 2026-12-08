---
schema_version: 1
id: FINANCE-RULE-347
type: business-rule
title: error-codes · PayCouponResultEnum…
domain: finance
tags:
- error-codes
- PayCouponResultEnum
- finance
- finance:error-codes.md#PayCouponResultEnum — 权益发放状态
summary: PayCouponResultEnum — 权益发放状态
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#PayCouponResultEnum — 权益发放状态
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#PayCouponResultEnum — 权益发放状态
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 379
  legacy_end_line: 388
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: PayCouponResultEnum — 权益发放状态
  conclusion: PayCouponResultEnum — 权益发放状态
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · PayCouponResultEnum…

## 定义
PayCouponResultEnum — 权益发放状态

## 结构
#### PayCouponResultEnum — 权益发放状态

> 与错误码不同，这是权益发放结果的状态枚举（白条券等），code 为数字。

| code | 含义 |
|------|------|
| 1 | 权益发放成功 |
| 2 | 权益发放失败[明确失败原因] |
| 3 | 未知情况（发放中/超时等） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#PayCouponResultEnum — 权益发放状态` |
