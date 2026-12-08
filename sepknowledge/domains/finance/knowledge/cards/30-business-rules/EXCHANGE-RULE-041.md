---
schema_version: 1
id: EXCHANGE-RULE-041
type: business-rule
title: 退款只做积分回滚
domain: exchange
tags:
- 兑换
- 发生退款时
- 积分商城
- 只监听退款消息
- 做对应的积分回滚
- 不参与资金流与退货物流
- exchange
- exchange-business-rules-041
summary: 发生退款时，积分商城只监听退款消息，做对应的积分回滚，不参与资金流与退货物流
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
  legacy_id: exchange-business-rules-041
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 124
  legacy_end_line: 124
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 混合支付与现金退款边界
  conclusion: 发生退款时，积分商城只监听退款消息，做对应的积分回滚，不参与资金流与退货物流
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款只做积分回滚

## 定义
发生退款时，积分商城只监听退款消息，做对应的积分回滚，不参与资金流与退货物流

## 结构
| 退款只做积分回滚 | 发生退款时，积分商城**只监听退款消息**，做对应的积分回滚，不参与资金流与退货物流 | `[arch:both]` | [from:代码], XM-9 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#混合支付与现金退款边界` |
