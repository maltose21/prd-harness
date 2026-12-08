---
schema_version: 1
id: POINTPAY-RULE-036
type: business-rule
title: 老链路·多后端
domain: point-pay
tags:
- 积分支付
- point-pay
- point-pay-responsibilities-012
summary: 老链路·多后端 [arch:jd-sep] 按渠道配置选择对应的积分后端：京豆渠道走京豆门面，其他渠道路由到对应业务方自有积分体系 京豆账本（京豆渠道，经门面）/ 各业务方积分体系（其他渠道） [from:代码 supplier
  策略=渠道配置选 bean]
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#积分扣减的多条路径（发起方不同，京豆渠道最终都落京豆账本）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-012
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 57
  legacy_end_line: 57
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 积分扣减的多条路径（发起方不同，京豆渠道最终都落京豆账本）
  conclusion: 老链路·多后端 [arch:jd-sep] 按渠道配置选择对应的积分后端：京豆渠道走京豆门面，其他渠道路由到对应业务方自有积分体系 京豆账本（京豆渠道，经门面）/ 各业务方积分体系（其他渠道） [from:代码 supplier
    策略=渠道配置选 bean]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 老链路·多后端

## 定义
老链路·多后端 [arch:jd-sep] 按渠道配置选择对应的积分后端：京豆渠道走京豆门面，其他渠道路由到对应业务方自有积分体系 京豆账本（京豆渠道，经门面）/ 各业务方积分体系（其他渠道） [from:代码 supplier 策略=渠道配置选 bean]

## 结构
| 老链路·多后端 | `[arch:jd-sep]` | 按渠道配置选择对应的积分后端：京豆渠道走京豆门面，其他渠道路由到对应业务方自有积分体系 | 京豆账本（京豆渠道，经门面）/ 各业务方积分体系（其他渠道） | [from:代码 supplier 策略=渠道配置选 bean] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#积分扣减的多条路径（发起方不同，京豆渠道最终都落京豆账本）` |
