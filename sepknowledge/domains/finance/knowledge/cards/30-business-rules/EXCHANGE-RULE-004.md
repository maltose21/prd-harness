---
schema_version: 1
id: EXCHANGE-RULE-004
type: business-rule
title: Path B 新链路（白名单内）
domain: exchange
tags:
- 兑换
- 枢纽把请求转发给新兑换系统
- 由其完成下单与履约
- 缓存预占
- Saga
- 编排
- exchange
- exchange-business-rules-004
summary: 枢纽把请求转发给新兑换系统，由其完成下单与履约（缓存预占、Saga 编排、权益发放）；扣分不经老链路、也不经积分发放中台，经京豆门面直落账本
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#兑换两链路分流规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-004
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 19
  legacy_end_line: 19
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 兑换两链路分流规则
  conclusion: 枢纽把请求转发给新兑换系统，由其完成下单与履约（缓存预占、Saga 编排、权益发放）；扣分不经老链路、也不经积分发放中台，经京豆门面直落账本
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# Path B 新链路（白名单内）

## 定义
枢纽把请求转发给新兑换系统，由其完成下单与履约（缓存预占、Saga 编排、权益发放）；扣分不经老链路、也不经积分发放中台，经京豆门面直落账本

## 结构
| Path B 新链路（白名单内） | 枢纽把请求转发给新兑换系统，由其完成下单与履约（缓存预占、Saga 编排、权益发放）；扣分**不经老链路、也不经积分发放中台**，经京豆门面直落账本 | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#兑换两链路分流规则` |
