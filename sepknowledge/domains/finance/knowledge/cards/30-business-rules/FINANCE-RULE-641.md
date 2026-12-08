---
schema_version: 1
id: FINANCE-RULE-641
type: business-rule
title: STK7 库存为负兜底
domain: finance
tags:
- STK7
- 库存为负兜底库存出现负值如何检测
- 拦截
- 冲正
- 为负时
- C
- 端展示什么
- finance
summary: 库存出现负值如何检测、拦截、冲正？为负时 C 端展示什么（无货/兜底）？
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
  legacy_id: finance-factor-STK7
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 216
  legacy_end_line: 216
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 库存出现负值如何检测、拦截、冲正？为负时 C 端展示什么（无货/兜底）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK7 库存为负兜底

## 定义
库存出现负值如何检测、拦截、冲正？为负时 C 端展示什么（无货/兜底）？

## 结构
| STK7 | 库存为负兜底 | 库存出现负值如何检测、拦截、冲正？为负时 C 端展示什么（无货/兜底）？ | 用户兑换到不存在的库存（真实 bug）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
