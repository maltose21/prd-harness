---
schema_version: 1
id: FINANCE-RULE-420
type: business-rule
title: 4010 商家已下线该商品
domain: finance
tags:
- '4010'
- 商家已下线该商品商家已下线该商品
- finance
- finance-EC-4010-L490
summary: 商家已下线该商品｜用户提示：商家已下线该商品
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
  legacy_id: finance-EC-4010-L490
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 490
  legacy_end_line: 490
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 4xxx 兑换订单 / 时间 / 商家 / 地址
  conclusion: 商家已下线该商品｜用户提示：商家已下线该商品
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 4010 商家已下线该商品

## 定义
商家已下线该商品｜用户提示：商家已下线该商品

## 结构
| 4010 | 商家已下线该商品 | 商家已下线该商品 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#4xxx 兑换订单 / 时间 / 商家 / 地址` |
