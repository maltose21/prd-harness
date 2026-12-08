---
schema_version: 1
id: POINTPAY-RULE-014
type: business-rule
title: 积分不足
domain: point-pay
tags:
- 积分支付
- 扣减失败
- 兑换终止
- 无需回滚
- 首步即失败
- point-pay
- point-pay-business-rules-014
summary: 扣减失败，兑换终止，无需回滚（首步即失败）
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分扣减（兑换时）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-014
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 57
  legacy_end_line: 57
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 积分扣减（兑换时）
  conclusion: 扣减失败，兑换终止，无需回滚（首步即失败）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分不足

## 定义
扣减失败，兑换终止，无需回滚（首步即失败）

## 结构
| 积分不足 | 扣减失败，兑换终止，无需回滚（首步即失败） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分扣减（兑换时）` |
