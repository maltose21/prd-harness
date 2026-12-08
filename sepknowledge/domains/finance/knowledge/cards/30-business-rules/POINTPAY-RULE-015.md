---
schema_version: 1
id: POINTPAY-RULE-015
type: business-rule
title: 积分渠道超时
domain: point-pay
tags:
- 积分支付
- 兑换终止
- 兑换失败
- 无需回滚
- point-pay
- point-pay-business-rules-015
summary: 兑换终止，兑换失败，无需回滚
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
  legacy_id: point-pay-business-rules-015
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 58
  legacy_end_line: 58
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 积分扣减（兑换时）
  conclusion: 兑换终止，兑换失败，无需回滚
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分渠道超时

## 定义
兑换终止，兑换失败，无需回滚

## 结构
| 积分渠道超时 | 兑换终止，兑换失败，无需回滚 [AI推断，待研发确认] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分扣减（兑换时）` |
