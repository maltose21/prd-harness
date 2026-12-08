---
schema_version: 1
id: FINANCE-RULE-636
type: business-rule
title: STK2 扣减校验前置（下限）
domain: finance
tags:
- STK2
- 扣减校验前置
- 下限
- 扣减前是否校验
- 库存
- 本次兑换量
- 库存不足时拦截还是放行
- finance
summary: 扣减前是否校验"库存≥本次兑换量"？库存不足时拦截还是放行？校验是否前置到创建订单时（CN2）？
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
  legacy_id: finance-factor-STK2
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 211
  legacy_end_line: 211
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 扣减前是否校验"库存≥本次兑换量"？库存不足时拦截还是放行？校验是否前置到创建订单时（CN2）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK2 扣减校验前置（下限）

## 定义
扣减前是否校验"库存≥本次兑换量"？库存不足时拦截还是放行？校验是否前置到创建订单时（CN2）？

## 结构
| STK2 | 扣减校验前置（下限） | 扣减前是否校验"库存≥本次兑换量"？库存不足时拦截还是放行？校验是否前置到创建订单时（CN2）？ | 库存为负、超卖 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
