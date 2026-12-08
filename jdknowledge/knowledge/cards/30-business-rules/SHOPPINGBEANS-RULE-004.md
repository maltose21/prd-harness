---
schema_version: 1
id: SHOPPINGBEANS-RULE-004
type: business-rule
title: 订单维度发豆台账需保存，返豆需求要写订单维度追溯
domain: shoppingbeans
tags:
- 订单维度发豆台账需保存
- 返豆需求要写订单维度追溯
- 购物返豆
- 返豆计算
- 实付金额
- 赠豆
- 改价返豆
- 调价扣减
summary: 订单维度发豆台账需保存，返豆需求要写订单维度追溯
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R003
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: OrderAccountTaskWorkServiceImpl.saveOrderSendAccount
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 订单维度发豆台账需保存，返豆需求要写订单维度追溯
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单维度发豆台账需保存，返豆需求要写订单维度追溯

## 定义
订单维度发豆台账需保存，返豆需求要写订单维度追溯

## 结构
- [admin.shoppingbeans.jd.local-R003] `OrderAccountTaskWorkServiceImpl.saveOrderSendAccount`：订单维度发豆台账需保存，返豆需求要写订单维度追溯(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点` |
