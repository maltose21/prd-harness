---
schema_version: 1
id: FINANCE-RULE-006
type: business-rule
title: 优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包…
domain: finance
tags:
- 优惠券
- COUPON
- VOP自营
- 权益商品
- 虚拟商品
- 京豆
- finance
- ExchangeWareTypeEnum.canCancelExchange=CANNOT_CANCEL
summary: 优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包 等不可取消
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#商品取消规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R011
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeWareTypeEnum.canCancelExchange=CANNOT_CANCEL
  rule_type: rule
  trigger: 商品取消规则
  conclusion: 优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包 等不可取消
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包…

## 定义
优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包 等不可取消

## 结构
| R011 | 优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包 等不可取消 | [from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange=CANNOT_CANCEL | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#商品取消规则` |
