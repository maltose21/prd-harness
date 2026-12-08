---
schema_version: 1
id: POINTPAY-RULE-045
type: business-rule
title: 关联（非直接 RPC）
domain: point-pay
tags:
- 积分支付
- 京豆抵现金抵扣规则
- bean
- deduction
- rule
- point-pay
- point-pay-responsibilities-021
summary: 京豆抵现金抵扣规则（bean-deduction-rule）
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-021
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 93
  legacy_end_line: 93
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 上下游依赖
  conclusion: 京豆抵现金抵扣规则（bean-deduction-rule）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 关联（非直接 RPC）

## 定义
京豆抵现金抵扣规则（bean-deduction-rule）

## 结构
| 关联（非直接 RPC） | 京豆抵现金抵扣规则（`bean-deduction-rule`） | 无直接调用 | 「下单时京豆抵现金」的算规则层，属**另一条业务线**；与积分商城「用积分兑换商品」无直接调用，仅最终都依赖京豆账本余额。积分商城的扣减**不应**挂到此仓 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#上下游依赖` |
