---
schema_version: 1
id: FINANCE-RULE-063
type: business-rule
title: jifen-soa · data-model · 状态/枚举
domain: finance
tags:
- data-model
- 状态/枚举
- finance
- jifen-soa:data-model#状态/枚举
summary: '状态/枚举 - OrderStatus: [E001]1=订单完成, [E002]2=订单取消；OrderSource: [E003]0=无, [E004]1=PC, [E005]2=移动, [E006]5=手Q订单, [E007]8=微信订单；OrderRelation:
  [E008]0=子单, [E009]1=父…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/data-model.md#状态/枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:data-model#状态/枚举
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 12
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  rule_type: section
  trigger: 状态/枚举
  conclusion: '状态/枚举 - OrderStatus: [E001]1=订单完成, [E002]2=订单取消；OrderSource: [E003]0=无, [E004]1=PC, [E005]2=移动, [E006]5=手Q订单,
    [E007]8=微信订单；OrderRelation: [E008]0=子单, [E009]1=父…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · data-model · 状态/枚举

## 定义
状态/枚举 - OrderStatus: [E001]1=订单完成, [E002]2=订单取消；OrderSource: [E003]0=无, [E004]1=PC, [E005]2=移动, [E006]5=手Q订单, [E007]8=微信订单；OrderRelation: [E008]0=子单, [E009]1=父…

## 结构
#### 状态/枚举

- OrderStatus: [E001]1=订单完成, [E002]2=订单取消；OrderSource: [E003]0=无, [E004]1=PC, [E005]2=移动, [E006]5=手Q订单, [E007]8=微信订单；OrderRelation: [E008]0=子单, [E009]1=父单 (last_verified:2026-11-02)。
- ExchangeJpeasStatus: [E010]0=PENDING, [E011]1=JPEAS_SUCCESS, [E012]-1=FAILURE (last_verified:2026-11-02)。
- ForceBalance: [E013]1=禁止, [E014]2=允许 (last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#状态/枚举` |
