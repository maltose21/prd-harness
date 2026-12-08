---
schema_version: 1
id: POINTPAY-RULE-031
type: business-rule
title: SaaS 发放规则层扣减（标准租户回调老架构执行）
domain: point-pay
tags:
- 积分支付
- point-pay
- point-pay-responsibilities-007
summary: SaaS 发放规则层扣减（标准租户回调老架构执行） [arch:point-shop-sep-score] 中台自身不存余额，标准租户（京兑）发放/扣减反向调老架构执行 [from:代码]
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#系统归属（按能力行内标注）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-007
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 47
  legacy_end_line: 47
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep-score
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: SaaS 发放规则层扣减（标准租户回调老架构执行） [arch:point-shop-sep-score] 中台自身不存余额，标准租户（京兑）发放/扣减反向调老架构执行 [from:代码]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# SaaS 发放规则层扣减（标准租户回调老架构执行）

## 定义
SaaS 发放规则层扣减（标准租户回调老架构执行） [arch:point-shop-sep-score] 中台自身不存余额，标准租户（京兑）发放/扣减反向调老架构执行 [from:代码]

## 结构
| SaaS 发放规则层扣减（标准租户回调老架构执行） | `[arch:point-shop-sep-score]` | 中台自身不存余额，标准租户（京兑）发放/扣减反向调老架构执行 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
