---
schema_version: 1
id: FINANCE-RULE-010
type: business-rule
title: 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等
domain: finance
tags:
- 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等
- finance
- UUIDCreator.create()
- finance-R022
summary: 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#支付规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R022
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: UUIDCreator.create()
  rule_type: rule
  trigger: 支付规则
  conclusion: 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等

## 定义
优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等

## 结构
| R022 | 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等 | [from:fin-point-mall代码] UUIDCreator.create() | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#支付规则` |
