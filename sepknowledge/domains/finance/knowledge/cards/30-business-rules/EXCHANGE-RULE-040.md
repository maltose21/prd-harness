---
schema_version: 1
id: EXCHANGE-RULE-040
type: business-rule
title: 积分商城不发起现金退款
domain: exchange
tags:
- 兑换
- 积分商城
- 从不发起现金退款
- 现金退款由京东支付平台处理
- exchange
- exchange-business-rules-040
summary: 积分商城从不发起现金退款；现金退款由京东支付平台处理
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#混合支付与现金退款边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-040
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 123
  legacy_end_line: 123
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 混合支付与现金退款边界
  conclusion: 积分商城从不发起现金退款；现金退款由京东支付平台处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分商城不发起现金退款

## 定义
积分商城从不发起现金退款；现金退款由京东支付平台处理

## 结构
| 积分商城不发起现金退款 | 积分商城**从不发起现金退款**；现金退款由京东支付平台处理 | `[arch:both]` | [from:代码], XM-9 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#混合支付与现金退款边界` |
