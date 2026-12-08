---
schema_version: 1
id: POINTPAY-RULE-044
type: business-rule
title: 关联（发放方向，非本模块直接调用）
domain: point-pay
tags:
- 积分支付
- 返豆发放来源
- 营销返豆等
- 京豆生态
- marketingbeans
- 等
- point-pay
- point-pay-responsibilities-020
summary: 返豆发放来源（营销返豆等，京豆生态 marketingbeans 等）
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-020
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 92
  legacy_end_line: 92
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 上下游依赖
  conclusion: 返豆发放来源（营销返豆等，京豆生态 marketingbeans 等）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 关联（发放方向，非本模块直接调用）

## 定义
返豆发放来源（营销返豆等，京豆生态 marketingbeans 等）

## 结构
| 关联（发放方向，非本模块直接调用） | 返豆发放来源（营销返豆等，京豆生态 `marketingbeans` 等） | 发放（income）上游 | 用户京豆「从哪来」的来源；与本模块「扣减/支付」属相反方向，列此用于厘清边界 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#上下游依赖` |
