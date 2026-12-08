---
schema_version: 1
id: FINANCE-RULE-424
type: business-rule
title: error-codes · 5xxx / 6xxx 收货地址 /…
domain: finance
tags:
- error-codes
- 5xxx / 6xxx 收货地址 / 修
- finance
- finance:error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
summary: 5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 495
  legacy_end_line: 512
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
  conclusion: 5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 5xxx / 6xxx 收货地址 /…

## 定义
5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签

## 结构
##### 5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 5001 | 没有查询到用户收货地址 | 没有查询到用户收货地址 |
| 6001 | 修改用户收货地址失败 | 修改用户收货地址失败 |
| 6002 | 兑换订单不存在（修改地址） | 兑换订单不存在 |
| 6003 | 该商品不支持修改地址 | 该商品不支持修改地址 |
| 6004 | 已修改过一次收货地址，无法再次更改 | 已修改过一次收货地址，无法再次更改 |
| 6005 | 当前兑换状态不能修改收货地址 | 当前兑换状态不能修改收货地址 |
| 6006 | 商家可能已发货，修改收货地址失败 | 商家可能已发货，修改收货地址失败 |
| 6101 | 签名验证失败 | 签名验证失败 |
| 6102 | 签名验证sepToken错误 | 签名验证sepToken错误 |
| 6103 | 验证外部用户失败 | 验证外部用户失败 |
| 6108 | 提交兑换超时异常 | 提交兑换超时异常 |
| 6109 | 兑换单已取消 | 兑换单已取消 |
| 6232 | ERP订单不允许取消 | ERP订单不允许取消 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#5xxx / 6xxx 收货地址 / 修改地址 / 取消 / 超时 / 验签` |
