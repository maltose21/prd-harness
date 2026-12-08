---
schema_version: 1
id: POINTPAY-RULE-041
type: business-rule
title: SaaS 发放规则层
domain: point-pay
tags:
- 积分支付
- point-pay
- point-pay-responsibilities-017
summary: SaaS 发放规则层 [arch:point-shop-sep-score] 配置发放规则、积分计划、发放渠道；标准租户的发放/扣减最终反向调老架构执行 [from:代码 se score channel]
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#积分渠道双层并存（非迁移关系）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-017
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 69
  legacy_end_line: 69
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep-score
  rule_type: rule
  trigger: 积分渠道双层并存（非迁移关系）
  conclusion: SaaS 发放规则层 [arch:point-shop-sep-score] 配置发放规则、积分计划、发放渠道；标准租户的发放/扣减最终反向调老架构执行 [from:代码 se score channel]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# SaaS 发放规则层

## 定义
SaaS 发放规则层 [arch:point-shop-sep-score] 配置发放规则、积分计划、发放渠道；标准租户的发放/扣减最终反向调老架构执行 [from:代码 se score channel]

## 结构
| SaaS 发放规则层 | `[arch:point-shop-sep-score]` | 配置发放规则、积分计划、发放渠道；标准租户的发放/扣减最终反向调老架构执行 | [from:代码 se_score_channel] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#积分渠道双层并存（非迁移关系）` |
