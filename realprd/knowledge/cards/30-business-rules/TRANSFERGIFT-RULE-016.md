---
schema_version: 1
id: TRANSFERGIFT-RULE-016
type: business-rule
title: transfer-gift · 历史坑与已排除方案
domain: transfer-gift
tags:
- 历史坑与已排除方案
- transfer-gift
- transfer-gift:历史坑与已排除方案
summary: 历史坑与已排除方案 - ⚠️ 核销和下单不是原子操作：红包核销成功但下单失败时需要冲正红包 - ⚠️ 退回流程和收礼流程共享履约逻辑，但充值目标账户不同（回发起人 vs 给收礼人） - ⚠️ 转赠次数限制是业务硬约束，超限时需要清晰的用户提示
confidence: tentative
source_refs:
- knowledge/product-facts/transfer-gift.md#历史坑与已排除方案
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:历史坑与已排除方案
  legacy_type: section
  legacy_path: product-facts/transfer-gift.md
  legacy_line: 41
  legacy_end_line: 46
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 历史坑与已排除方案
  conclusion: 历史坑与已排除方案 - ⚠️ 核销和下单不是原子操作：红包核销成功但下单失败时需要冲正红包 - ⚠️ 退回流程和收礼流程共享履约逻辑，但充值目标账户不同（回发起人 vs 给收礼人） - ⚠️ 转赠次数限制是业务硬约束，超限时需要清晰的用户提示
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 历史坑与已排除方案

## 定义
历史坑与已排除方案 - ⚠️ 核销和下单不是原子操作：红包核销成功但下单失败时需要冲正红包 - ⚠️ 退回流程和收礼流程共享履约逻辑，但充值目标账户不同（回发起人 vs 给收礼人） - ⚠️ 转赠次数限制是业务硬约束，超限时需要清晰的用户提示

## 结构
#### 历史坑与已排除方案

- ⚠️ 核销和下单不是原子操作：红包核销成功但下单失败时需要冲正红包
- ⚠️ 退回流程和收礼流程共享履约逻辑，但充值目标账户不同（回发起人 vs 给收礼人）
- ⚠️ 转赠次数限制是业务硬约束，超限时需要清晰的用户提示

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/transfer-gift.md#历史坑与已排除方案` |
