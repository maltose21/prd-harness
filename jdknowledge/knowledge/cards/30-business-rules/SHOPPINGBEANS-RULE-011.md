---
schema_version: 1
id: SHOPPINGBEANS-RULE-011
type: business-rule
title: 订单发豆完成后的计费消息发送需先过计费过滤
domain: shoppingbeans
tags:
- 订单发豆完成后的计费消息发送需先过计费过滤
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
- 调价扣减
summary: 订单发豆完成后的计费消息发送需先过计费过滤；多倍返流水单独判断是否满足多倍返计费消息条件，避免把大盘不计费规则误套到多倍返。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R008
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: OrderJpeasMqWorkServiceImpl.sendAwardMqMessage
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 订单发豆完成后的计费消息发送需先过计费过滤；多倍返流水单独判断是否满足多倍返计费消息条件，避免把大盘不计费规则误套到多倍返。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单发豆完成后的计费消息发送需先过计费过滤

## 定义
订单发豆完成后的计费消息发送需先过计费过滤；多倍返流水单独判断是否满足多倍返计费消息条件，避免把大盘不计费规则误套到多倍返。

## 结构
- [admin.shoppingbeans.jd.local-R008] `OrderJpeasMqWorkServiceImpl.sendAwardMqMessage`：订单发豆完成后的计费消息发送需先过计费过滤；多倍返流水单独判断是否满足多倍返计费消息条件，避免把大盘不计费规则误套到多倍返。(来源:TRD-2025-Q2-10-施坦威计费系分+TRD-2025-Q2-16-多倍返上线,代码已验证OrderJpeasMqWorkServiceImpl.sendAwardMqMessage,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
