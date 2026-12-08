---
schema_version: 1
id: FINANCE-RULE-638
type: business-rule
title: STK4 活动周期库存边界（开始分配↔结束归还）
domain: finance
tags:
- STK4
- 活动周期库存边界
- 开始分配
- 结束归还
- 活动开始时从基础库存分配多少给活动
- 活动结束时把活动
- 剩余
- finance
summary: 活动开始时从基础库存分配多少给活动？活动结束时把活动 剩余 库存归还，还是被误 清零 ？归还量=活动分配-已兑换吗？活动结束瞬间在途未终态的兑换单如何计入？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-STK4
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 213
  legacy_end_line: 213
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 活动开始时从基础库存分配多少给活动？活动结束时把活动 剩余 库存归还，还是被误 清零 ？归还量=活动分配-已兑换吗？活动结束瞬间在途未终态的兑换单如何计入？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK4 活动周期库存边界（开始分配↔结束归还）

## 定义
活动开始时从基础库存分配多少给活动？活动结束时把活动 剩余 库存归还，还是被误 清零 ？归还量=活动分配-已兑换吗？活动结束瞬间在途未终态的兑换单如何计入？

## 结构
| STK4 | 活动周期库存边界（开始分配↔结束归还）| 活动开始时从基础库存分配多少给活动？活动结束时把活动**剩余**库存归还，还是被误**清零**？归还量=活动分配-已兑换吗？活动结束瞬间在途未终态的兑换单如何计入？ | 活动结束库存被清零（真实 bug）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
