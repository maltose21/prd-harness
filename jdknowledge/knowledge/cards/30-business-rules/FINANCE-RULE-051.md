---
schema_version: 1
id: FINANCE-RULE-051
type: business-rule
title: jifen-soa · business-rules · 代码同步…
domain: finance
tags:
- business-rules
- 代码同步2026-11-jifen-soa
- finance
- jifen-soa:business-rules#代码同步2026-11-jifen-soa
summary: '[代码同步2026-11-jifen-soa] - [jifen-soa-R018] JpeasTaskServiceBase.filterPinAndProduct ：订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#代码同步2026-11-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:business-rules#代码同步2026-11-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 36
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  rule_type: section
  trigger: 代码同步2026-11-jifen-soa
  conclusion: '[代码同步2026-11-jifen-soa] - [jifen-soa-R018] JpeasTaskServiceBase.filterPinAndProduct ：订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · business-rules · 代码同步…

## 定义
[代码同步2026-11-jifen-soa] - [jifen-soa-R018] JpeasTaskServiceBase.filterPinAndProduct ：订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单…

## 结构
#### [代码同步2026-11-jifen-soa]

- [jifen-soa-R018] `JpeasTaskServiceBase.filterPinAndProduct`：订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单快照的任务场景没有商品标可用，仍按号段口径判定，PRD 涉及订单返豆商品范围时需按双口径描述(last_verified:2026-11-02)。
- [jifen-soa-R019] `JingBeanJsfChargeBackFacadeImpl.reverseChargeback`：退单冲正接口的成功判断以"接收成功"码（6666 受理口径）为准，与发豆/扣豆通用的"赠送成功"码（0000）是两套口径，PRD 描述退单结果判断与调用方对接时不得混用(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#代码同步2026-11-jifen-soa` |
