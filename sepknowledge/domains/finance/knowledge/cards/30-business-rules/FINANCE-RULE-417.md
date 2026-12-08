---
schema_version: 1
id: FINANCE-RULE-417
type: business-rule
title: error-codes · 4xxx 兑换订单 / 时间 / 商家…
domain: finance
tags:
- error-codes
- 4xxx 兑换订单 / 时间 / 商家
- finance
- finance:error-codes.md#4xxx 兑换订单 / 时间 / 商家 / 地址
summary: 4xxx 兑换订单 / 时间 / 商家 / 地址
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#4xxx 兑换订单 / 时间 / 商家 / 地址
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#4xxx 兑换订单 / 时间 / 商家 / 地址
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 484
  legacy_end_line: 494
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4xxx 兑换订单 / 时间 / 商家 / 地址
  conclusion: 4xxx 兑换订单 / 时间 / 商家 / 地址
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 4xxx 兑换订单 / 时间 / 商家…

## 定义
4xxx 兑换订单 / 时间 / 商家 / 地址

## 结构
##### 4xxx 兑换订单 / 时间 / 商家 / 地址

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 4001 | 兑换订单不存在 | 兑换订单不存在 |
| 4002 | 当前时间不可兑，请您关注一下活动规则，稍后再来吧~~~ | 同左 |
| 4010 | 商家已下线该商品 | 商家已下线该商品 |
| 4011 | 商家不支持商品兑换 | 商家不支持商品兑换 |
| 4024 | 抱歉，当前收货地址不支持兑换～ | 抱歉，当前收货地址不支持兑换～ |
| 4026 | 非常抱歉，您不满足兑换条件，请兑换其他商品 | 同左 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#4xxx 兑换订单 / 时间 / 商家 / 地址` |
