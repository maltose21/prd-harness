---
schema_version: 1
id: POINTPAY-RULE-042
type: business-rule
title: 纯积分支付
domain: point-pay
tags:
- 积分支付
- 全部以积分
- 京豆
- 兑换
- 扣减经京豆门面落账本
- point-pay
- point-pay-responsibilities-018
summary: 全部以积分（京豆）兑换，扣减经京豆门面落账本
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#支付：纯积分 vs 混合支付
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-018
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 81
  legacy_end_line: 81
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 支付：纯积分 vs 混合支付
  conclusion: 全部以积分（京豆）兑换，扣减经京豆门面落账本
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 纯积分支付

## 定义
全部以积分（京豆）兑换，扣减经京豆门面落账本

## 结构
| 纯积分支付 | 全部以积分（京豆）兑换，扣减经京豆门面落账本 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#支付：纯积分 vs 混合支付` |
