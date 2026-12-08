---
schema_version: 1
id: JDK-INT-008
type: integration
title: 用豆/返豆屏蔽申请与审批记录
domain: finance
tags:
- p2-newadmin-jpos-005
- finance
- integration
- 代码同步
summary: 按类目/商品/店铺/订单类型提交屏蔽用豆或返豆申请，维护审批中防重及审批轨迹。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L647-L647
- capability-map/capability-index.yaml#L82-L82
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-newadmin-jpos-005
  operation: add
  confidence: source_backed
  upstream:
  - 业务申请人
  - JoySky 审批/轨迹 MQ
  downstream:
  - 屏蔽申请日志
  sink_flag: pending_review
  legacy_id: p2-newadmin-jpos-005
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 用豆/返豆屏蔽申请与审批记录

## 定义
按类目/商品/店铺/订单类型提交屏蔽用豆或返豆申请，维护审批中防重及审批轨迹。

## 结构
按类目/商品/店铺/订单类型提交屏蔽用豆或返豆申请，维护审批中防重及审批轨迹。

仅路由“屏蔽申请/审批记录”；实际屏蔽执行器不在本增量，必须标待补，不得把下游扩写为已生效黑名单。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L647-L647` |
