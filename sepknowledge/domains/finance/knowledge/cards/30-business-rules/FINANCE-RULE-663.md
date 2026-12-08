---
schema_version: 1
id: FINANCE-RULE-663
type: business-rule
title: thinking-model-checklist · 状态流转类（…
domain: finance
tags:
- thinking-model-checklist
- 状态流转类（兑换下单/退单/退款发起/订
- finance
- finance:thinking-model-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）
summary: 状态流转类（兑换下单/退单/退款发起/订单状态）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 64
  legacy_end_line: 70
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 状态流转类（兑换下单/退单/退款发起/订单状态）
  conclusion: 状态流转类（兑换下单/退单/退款发起/订单状态）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 状态流转类（…

## 定义
状态流转类（兑换下单/退单/退款发起/订单状态）

## 结构
##### 状态流转类（兑换下单/退单/退款发起/订单状态）
| 等级 | 必要模式组合 |
|------|------------|
| A级 | SM1状态全枚举 + SM3终态定义 + SM4失败非对称路由 + E3回滚范围(含STK3库存释放) + COMP1补偿链路 |
| B级 | SM1部分 + E3有但不完整 + 无悬空中间态 |
| C级 | 状态机和回滚均缺失 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）` |
