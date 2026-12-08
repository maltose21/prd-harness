---
schema_version: 1
id: POINTPAY-RULE-019
type: business-rule
title: 现金退款由主站发起
domain: point-pay
tags:
- 积分支付
- 混合支付的现金退款由主站发起
- 积分商城
- 从不发起现金退款
- point-pay
- point-pay-business-rules-019
summary: 混合支付的现金退款由主站发起，积分商城从不发起现金退款
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#混合支付退款边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-019
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 80
  legacy_end_line: 80
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 混合支付退款边界
  conclusion: 混合支付的现金退款由主站发起，积分商城从不发起现金退款
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 现金退款由主站发起

## 定义
混合支付的现金退款由主站发起，积分商城从不发起现金退款

## 结构
| 现金退款由主站发起 | 混合支付的现金退款由主站发起，积分商城**从不发起现金退款** | 主站收银台（积分商城外） | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#混合支付退款边界` |
