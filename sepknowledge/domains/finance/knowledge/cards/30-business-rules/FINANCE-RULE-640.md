---
schema_version: 1
id: FINANCE-RULE-640
type: business-rule
title: STK6 并发扣减/超卖防护
domain: finance
tags:
- STK6
- 并发扣减
- 超卖防护高并发同一商品并发扣减如何防超量
- 用什么保证原子性
- 幂等键
- E6
- 行锁
- finance
summary: 高并发同一商品并发扣减如何防超量？用什么保证原子性（幂等键 E6 + 行锁/乐观锁/下限校验）？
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
  legacy_id: finance-factor-STK6
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 215
  legacy_end_line: 215
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 高并发同一商品并发扣减如何防超量？用什么保证原子性（幂等键 E6 + 行锁/乐观锁/下限校验）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK6 并发扣减/超卖防护

## 定义
高并发同一商品并发扣减如何防超量？用什么保证原子性（幂等键 E6 + 行锁/乐观锁/下限校验）？

## 结构
| STK6 | 并发扣减/超卖防护 | 高并发同一商品并发扣减如何防超量？用什么保证原子性（幂等键 E6 + 行锁/乐观锁/下限校验）？ | 超卖 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
