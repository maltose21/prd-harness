---
schema_version: 1
id: POINTPAY-RULE-013
type: business-rule
title: 两条兑换扣分链路
domain: point-pay
tags:
- 积分支付
- 老链路在老架构内直接完成多后端供应方扣分
- 新链路由新架构经京豆门面落账
- 既不经老架构积分渠道
- 也不经
- SaaS
- point-pay
- point-pay-business-rules-013
summary: 老链路在老架构内直接完成多后端供应方扣分；新链路由新架构经京豆门面落账（既不经老架构积分渠道、也不经 SaaS 发放中台）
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
  legacy_id: point-pay-business-rules-013
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 积分渠道选择规则
  conclusion: 老链路在老架构内直接完成多后端供应方扣分；新链路由新架构经京豆门面落账（既不经老架构积分渠道、也不经 SaaS 发放中台）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 两条兑换扣分链路

## 定义
老链路在老架构内直接完成多后端供应方扣分；新链路由新架构经京豆门面落账（既不经老架构积分渠道、也不经 SaaS 发放中台）

## 结构
| 两条兑换扣分链路 | 老链路在老架构内直接完成多后端供应方扣分；新链路由新架构经京豆门面落账（既不经老架构积分渠道、也不经 SaaS 发放中台） | 老 `[arch:jd-sep]` / 新 `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分渠道选择规则` |
