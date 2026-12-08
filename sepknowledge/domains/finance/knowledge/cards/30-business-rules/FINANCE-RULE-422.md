---
schema_version: 1
id: FINANCE-RULE-422
type: business-rule
title: 4024 抱歉，当前收货地址不支持兑换～
domain: finance
tags:
- '4024'
- 抱歉
- 当前收货地址不支持兑换
- finance
- finance-EC-4024-L492
summary: 抱歉，当前收货地址不支持兑换～｜用户提示：抱歉，当前收货地址不支持兑换～
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#4xxx 兑换订单 / 时间 / 商家 / 地址
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-4024-L492
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 492
  legacy_end_line: 492
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 4xxx 兑换订单 / 时间 / 商家 / 地址
  conclusion: 抱歉，当前收货地址不支持兑换～｜用户提示：抱歉，当前收货地址不支持兑换～
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 4024 抱歉，当前收货地址不支持兑换～

## 定义
抱歉，当前收货地址不支持兑换～｜用户提示：抱歉，当前收货地址不支持兑换～

## 结构
| 4024 | 抱歉，当前收货地址不支持兑换～ | 抱歉，当前收货地址不支持兑换～ |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#4xxx 兑换订单 / 时间 / 商家 / 地址` |
