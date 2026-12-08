---
schema_version: 1
id: POINTPAY-RULE-011
type: business-rule
title: 渠道双层并存
domain: point-pay
tags:
- 积分支付
- 积分渠道分两层
- 一层负责
- 选择对接哪个积分供应方
- 适配选择层
- point-pay
- point-pay-business-rules-011
summary: 积分渠道分两层：一层负责"选择对接哪个积分供应方"（适配选择层），一层负责 SaaS 化的发放规则层；两层并存，不是新老迁移关系
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分渠道选择规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-011
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 41
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 积分渠道选择规则
  conclusion: 积分渠道分两层：一层负责"选择对接哪个积分供应方"（适配选择层），一层负责 SaaS 化的发放规则层；两层并存，不是新老迁移关系
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 渠道双层并存

## 定义
积分渠道分两层：一层负责"选择对接哪个积分供应方"（适配选择层），一层负责 SaaS 化的发放规则层；两层并存，不是新老迁移关系

## 结构
| 渠道双层并存 | 积分渠道分两层：一层负责"选择对接哪个积分供应方"（适配选择层），一层负责 SaaS 化的发放规则层；两层并存，不是新老迁移关系 | 适配选择层 `[arch:jd-sep]` / SaaS 发放规则层 `[arch:point-shop-sep-score]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分渠道选择规则` |
