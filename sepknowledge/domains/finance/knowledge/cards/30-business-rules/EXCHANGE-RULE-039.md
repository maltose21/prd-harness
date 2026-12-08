---
schema_version: 1
id: EXCHANGE-RULE-039
type: business-rule
title: 状态由消息驱动
domain: exchange
tags:
- 兑换
- 此类订单的状态由
- ERP
- 订单生命周期消息驱动
- 完成
- 取消
- exchange
- exchange-business-rules-039
summary: 此类订单的状态由 ERP 订单生命周期消息驱动（完成/取消/出库/退款等）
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
  legacy_id: exchange-business-rules-039
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 122
  legacy_end_line: 122
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 混合支付与现金退款边界
  conclusion: 此类订单的状态由 ERP 订单生命周期消息驱动（完成/取消/出库/退款等）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 状态由消息驱动

## 定义
此类订单的状态由 ERP 订单生命周期消息驱动（完成/取消/出库/退款等）

## 结构
| 状态由消息驱动 | 此类订单的状态由 ERP 订单生命周期消息驱动（完成/取消/出库/退款等）| `[arch:both]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#混合支付与现金退款边界` |
