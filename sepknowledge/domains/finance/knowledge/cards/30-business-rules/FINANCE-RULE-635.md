---
schema_version: 1
id: FINANCE-RULE-635
type: business-rule
title: STK1 预占 vs 实扣时机
domain: finance
tags:
- STK1
- 预占
- vs
- 实扣时机兑换在哪一步锁库存
- 提交时预占
- 还是支付
- 履约成功才实扣
- finance
summary: 兑换在哪一步锁库存——提交时预占、还是支付/履约成功才实扣？预占和实扣之间的时间窗多长？预占超时未支付如何释放？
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
  legacy_id: finance-factor-STK1
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 210
  legacy_end_line: 210
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 兑换在哪一步锁库存——提交时预占、还是支付/履约成功才实扣？预占和实扣之间的时间窗多长？预占超时未支付如何释放？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK1 预占 vs 实扣时机

## 定义
兑换在哪一步锁库存——提交时预占、还是支付/履约成功才实扣？预占和实扣之间的时间窗多长？预占超时未支付如何释放？

## 结构
| STK1 | 预占 vs 实扣时机 | 兑换在哪一步锁库存——提交时预占、还是支付/履约成功才实扣？预占和实扣之间的时间窗多长？预占超时未支付如何释放？ | 库存被占死/超卖 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
