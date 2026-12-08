---
schema_version: 1
id: POINTPAY-RULE-043
type: business-rule
title: 混合支付（积分 + 现金）
domain: point-pay
tags:
- 积分支付
- 现金部分为
- ERP
- 订单
- 现金走
- 主站收银台
- point-pay
- point-pay-responsibilities-019
summary: 现金部分为 ERP 订单：现金走主站收银台完成，支付状态由消息（MQ）驱动回流到兑换单；新架构从不自行发起现金退款，现金侧退款由主站支付链路负责
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#支付：纯积分 vs 混合支付
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-019
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 82
  legacy_end_line: 82
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 支付：纯积分 vs 混合支付
  conclusion: 现金部分为 ERP 订单：现金走主站收银台完成，支付状态由消息（MQ）驱动回流到兑换单；新架构从不自行发起现金退款，现金侧退款由主站支付链路负责
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 混合支付（积分 + 现金）

## 定义
现金部分为 ERP 订单：现金走主站收银台完成，支付状态由消息（MQ）驱动回流到兑换单；新架构从不自行发起现金退款，现金侧退款由主站支付链路负责

## 结构
| 混合支付（积分 + 现金） | 现金部分为 ERP 订单：现金走**主站收银台**完成，支付状态由消息（MQ）驱动回流到兑换单；**新架构从不自行发起现金退款**，现金侧退款由主站支付链路负责 | [from:代码 fin-point-mall 混合支付] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#支付：纯积分 vs 混合支付` |
