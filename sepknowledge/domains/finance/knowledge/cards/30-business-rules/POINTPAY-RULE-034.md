---
schema_version: 1
id: POINTPAY-RULE-034
type: business-rule
title: 混合支付现金部分
domain: point-pay
tags:
- 积分支付
- 主站收银台
- point-pay
- point-pay-responsibilities-010
summary: + 主站收银台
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
  legacy_id: point-pay-responsibilities-010
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 50
  legacy_end_line: 50
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: + 主站收银台
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 混合支付现金部分

## 定义
+ 主站收银台

## 结构
| 混合支付现金部分 | `[arch:fin-point-mall]` + 主站收银台 | 现金部分为 ERP 订单，现金走主站收银台，状态由消息驱动回流 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
