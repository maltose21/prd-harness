---
schema_version: 1
id: FINANCE-RULE-702
type: business-rule
title: writer-step-checklist · 状态流转类（兑换下…
domain: finance
tags:
- writer-step-checklist
- 状态流转类（兑换下单/退单/退款发起/订
- finance
- finance:writer-step-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）
summary: 状态流转类（兑换下单/退单/退款发起/订单状态）
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 37
  legacy_end_line: 49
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

# writer-step-checklist · 状态流转类（兑换下…

## 定义
状态流转类（兑换下单/退单/退款发起/订单状态）

## 结构
##### 状态流转类（兑换下单/退单/退款发起/订单状态）
- □ 状态全枚举（SM1），无遗漏中间态
- □ 每个状态的合法转移关系画出
- □ 检查无悬空中间态（进得去出不来）
- □ 终态定义（SM3），终态后异常能否回退写明
- □ 回滚范围（E3）：每个中间态失败回滚哪些、顺序；**含库存释放/归还（STK3）**
- □ 补偿链路（COMP1-3）：失败点→补偿动作→补偿失败二次兜底→补偿期间用户可见状态
- □ 异步超时（SM2）：超时判定+超时后状态去向
- □ **逆向辨别（CN5）：含"退/取消/回滚"先对号 5 种退语义——退积分/退券/取消=本域；退现金/物流=越界（京东支付平台/ERP）**
- □ 过期退触发源消歧（CN6，过期mq/退款mq/主动）；退分vs返限购解耦（CN7效期断开）
- □ 可退窗口（CN8）+ 多入口收口防套利（CN9）——含取消/退时
- □ 转移变体额外：权属转移+claim/revoke幂等+过期回收+双方可见性

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#状态流转类（兑换下单/退单/退款发起/订单状态）` |
