---
schema_version: 1
id: EXCHANGE-RULE-012
type: business-rule
title: 支付链接
domain: exchange
tags:
- 兑换
- ERP
- 订单需生成支付链接
- 生成失败不影响兑换单成功
- exchange
- exchange-business-rules-012
summary: ERP 订单需生成支付链接，生成失败不影响兑换单成功
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-009
fields:
  legacy_id: exchange-business-rules-012
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 34
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: ERP 订单需生成支付链接，生成失败不影响兑换单成功
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 支付链接

## 定义
ERP 订单需生成支付链接，生成失败不影响兑换单成功

## 结构
| 支付链接 | ERP 订单需生成支付链接，生成失败不影响兑换单成功 | `[arch:fin-point-mall]` | R021 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |

关联卡：
- `FINANCE-RULE-009`
