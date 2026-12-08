---
schema_version: 1
id: FINANCE-RULE-610
type: business-rule
title: CN5 逆向路径辨别（回滚≠退款≠状态机补偿）⚠️越界陷阱
domain: finance
tags:
- CN5
- 逆向路径辨别
- 回滚
- 退款
- 状态机补偿
- 越界陷阱这个
- 逆向
- finance
summary: 这个"逆向/回滚"是哪一种？①兑换提单同步回滚（积分商城职责）②兑换状态机回滚补偿（积分商城职责）③订单取消退款（ 京东支付平台 退款 + ERP/京东物流 退货， 不经过积分商城 ，积分商城域不展开）。混淆会导致写出越界 PRD
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#消费/核销类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-CN5
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 107
  legacy_end_line: 107
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 这个"逆向/回滚"是哪一种？①兑换提单同步回滚（积分商城职责）②兑换状态机回滚补偿（积分商城职责）③订单取消退款（ 京东支付平台 退款 + ERP/京东物流 退货， 不经过积分商城 ，积分商城域不展开）。混淆会导致写出越界
    PRD
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN5 逆向路径辨别（回滚≠退款≠状态机补偿）⚠️越界陷阱

## 定义
这个"逆向/回滚"是哪一种？①兑换提单同步回滚（积分商城职责）②兑换状态机回滚补偿（积分商城职责）③订单取消退款（ 京东支付平台 退款 + ERP/京东物流 退货， 不经过积分商城 ，积分商城域不展开）。混淆会导致写出越界 PRD

## 结构
| CN5 | 逆向路径辨别（回滚≠退款≠状态机补偿）⚠️越界陷阱 | 这个"逆向/回滚"是哪一种？①兑换提单同步回滚（积分商城职责）②兑换状态机回滚补偿（积分商城职责）③订单取消退款（**京东支付平台**退款 + **ERP/京东物流**退货，**不经过积分商城**，积分商城域不展开）。混淆会导致写出越界 PRD | 把退款/物流需求误纳入积分商城（违反核心原则1）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |
