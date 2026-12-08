---
schema_version: 1
id: JDK-INT-002
type: integration
title: 积分商城老架构兑换/活动商品/积分操作
domain: sep
tags:
- p2-jd-sep-001
- sep
- integration
- 代码同步
summary: 在既有职责上增加管理端积压 Saga 查询和单事务手动恢复代理；恢复规则仍归 fin-point-mall。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L353-L353
- capability-map/capability-index.yaml#L30-L30
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-jd-sep-001
  operation: update
  confidence: source_backed
  upstream:
  - 管理端运营/运维用户
  downstream:
  - fin-point-mall ExchangeOrderRecoveryApi
  sink_flag: pending_review
  legacy_id: p2-jd-sep-001
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 积分商城老架构兑换/活动商品/积分操作

## 定义
在既有职责上增加管理端积压 Saga 查询和单事务手动恢复代理；恢复规则仍归 fin-point-mall。

## 结构
在既有职责上增加管理端积压 Saga 查询和单事务手动恢复代理；恢复规则仍归 fin-point-mall。

edge-019 可保留并补充该具体场景证据；不要把 jd-sep 写成 Saga 恢复策略实现方。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L353-L353` |
