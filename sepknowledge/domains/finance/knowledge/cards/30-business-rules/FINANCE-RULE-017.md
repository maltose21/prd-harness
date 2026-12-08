---
schema_version: 1
id: FINANCE-RULE-017
type: business-rule
title: 两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理
domain: finance
tags:
- 两种订单类型
- ERP订单
- '1'
- 走京东物流
- SEP订单
- '2'
- finance
- OrderTypeEnum
summary: 两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#订单类型规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R060
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 57
  legacy_end_line: 57
  last_verified_basis: legacy_last_verified
  code_anchor: OrderTypeEnum
  rule_type: rule
  trigger: 订单类型规则
  conclusion: 两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理

## 定义
两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理

## 结构
| R060 | 两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理 | [from:fin-point-mall代码] OrderTypeEnum | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#订单类型规则` |
