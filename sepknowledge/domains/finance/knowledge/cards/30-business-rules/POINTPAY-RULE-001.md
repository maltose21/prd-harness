---
schema_version: 1
id: POINTPAY-RULE-001
type: business-rule
title: 两种支付方式
domain: point-pay
tags:
- 积分支付
- 纯积分支付
- 混合支付
- 积分
- 现金
- point-pay
- point-pay-business-rules-001
summary: 纯积分支付、混合支付（积分+现金）
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-008
fields:
  legacy_id: point-pay-business-rules-001
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 14
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 业务规则
  conclusion: 纯积分支付、混合支付（积分+现金）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 两种支付方式

## 定义
纯积分支付、混合支付（积分+现金）

## 结构
| 两种支付方式 | 纯积分支付、混合支付（积分+现金） | R020 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#业务规则` |

关联卡：
- `FINANCE-RULE-008`
