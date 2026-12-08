---
schema_version: 1
id: POINTPAY-RULE-035
type: business-rule
title: 积分与支付能力整体
domain: point-pay
tags:
- 积分支付
- point-pay
- point-pay-responsibilities-011
summary: 积分与支付能力整体 [arch:multi] 跨账本/门面/老架构/新架构/中台/通兑分层协作 [from:代码]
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
  legacy_id: point-pay-responsibilities-011
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 51
  legacy_end_line: 51
  last_verified_basis: legacy_index_generated_at
  arch: multi
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: 积分与支付能力整体 [arch:multi] 跨账本/门面/老架构/新架构/中台/通兑分层协作 [from:代码]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分与支付能力整体

## 定义
积分与支付能力整体 [arch:multi] 跨账本/门面/老架构/新架构/中台/通兑分层协作 [from:代码]

## 结构
| 积分与支付能力整体 | `[arch:multi]` | 跨账本/门面/老架构/新架构/中台/通兑分层协作 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
