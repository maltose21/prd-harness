---
schema_version: 1
id: JDK-INT-004
type: integration
title: 活动权限审批结果与用户状态同步
domain: jobs
tags:
- p2-newsoa-jpos-002
- jobs
- integration
- 代码同步
summary: 消费权限 JoySky 结果，创建/续期/注销权限与关系，并同步主数据用户状态。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L553-L553
- capability-map/capability-index.yaml#L47-L47
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-newsoa-jpos-002
  operation: add
  confidence: source_backed
  upstream:
  - JoySky 审批/轨迹 MQ
  - HR 主数据
  downstream:
  - 活动权限表
  - 活动 erpId
  - 审批日志
  sink_flag: pending_review
  legacy_id: p2-newsoa-jpos-002
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 活动权限审批结果与用户状态同步

## 定义
消费权限 JoySky 结果，创建/续期/注销权限与关系，并同步主数据用户状态。

## 结构
消费权限 JoySky 结果，创建/续期/注销权限与关系，并同步主数据用户状态。

作为 finance 权限能力的 jobs 执行侧辅能力；调度清单未接入的自动运行状态必须单列待核。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L553-L553` |
