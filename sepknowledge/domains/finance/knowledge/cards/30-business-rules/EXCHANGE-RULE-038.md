---
schema_version: 1
id: EXCHANGE-RULE-038
type: business-rule
title: 混合支付 = ERP 订单
domain: exchange
tags:
- 兑换
- 混合支付
- 积分
- 现金
- 兑换属
- ERP
- exchange
- exchange-business-rules-038
summary: 混合支付（积分 + 现金）兑换属 ERP 订单；现金部分走京东主站收银台结算，不在积分商城内收银
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#混合支付与现金退款边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-008
fields:
  legacy_id: exchange-business-rules-038
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 121
  legacy_end_line: 121
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 混合支付与现金退款边界
  conclusion: 混合支付（积分 + 现金）兑换属 ERP 订单；现金部分走京东主站收银台结算，不在积分商城内收银
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 混合支付 = ERP 订单

## 定义
混合支付（积分 + 现金）兑换属 ERP 订单；现金部分走京东主站收银台结算，不在积分商城内收银

## 结构
| 混合支付 = ERP 订单 | 混合支付（积分 + 现金）兑换属 ERP 订单；现金部分走京东主站收银台结算，**不在积分商城内收银** | `[arch:fin-point-mall]` | R020, [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#混合支付与现金退款边界` |

关联卡：
- `FINANCE-RULE-008`
