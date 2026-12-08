---
schema_version: 1
id: FINANCE-RULE-216
type: business-rule
title: error-codes · P-5xxx 修改收货地址
domain: finance
tags:
- error-codes
- P-5xxx 修改收货地址
- finance
- finance:error-codes.md#P-5xxx 修改收货地址
summary: P-5xxx 修改收货地址
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-5xxx 修改收货地址
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#P-5xxx 修改收货地址
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 210
  legacy_end_line: 219
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: P-5xxx 修改收货地址
  conclusion: P-5xxx 修改收货地址
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · P-5xxx 修改收货地址

## 定义
P-5xxx 修改收货地址

## 结构
#### P-5xxx 修改收货地址

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-5001 | 未查询到交易记录 | 未查询到交易记录 |
| P-5002 | 该商品不支持修改地址 | 该商品不支持修改地址 |
| P-5003 | 只能修改一次收货地址 | 只能修改一次收货地址 |
| P-5004 | 当前兑换状态不能修改收货地址 | 当前兑换状态不能修改收货地址 |
| P-5005 | 商家可能已发货，修改收货地址失败 | 商家可能已发货，修改收货地址失败 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-5xxx 修改收货地址` |
