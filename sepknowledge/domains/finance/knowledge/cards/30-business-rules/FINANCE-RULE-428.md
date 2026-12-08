---
schema_version: 1
id: FINANCE-RULE-428
type: business-rule
title: 6003 该商品不支持修改地址
domain: finance
tags:
- '6003'
- 该商品不支持修改地址该商品不支持修改地址
- finance
- finance-EC-6003-L502
summary: 该商品不支持修改地址｜用户提示：该商品不支持修改地址
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-6003-L502
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 502
  legacy_end_line: 502
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
  conclusion: 该商品不支持修改地址｜用户提示：该商品不支持修改地址
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 6003 该商品不支持修改地址

## 定义
该商品不支持修改地址｜用户提示：该商品不支持修改地址

## 结构
| 6003 | 该商品不支持修改地址 | 该商品不支持修改地址 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签` |
