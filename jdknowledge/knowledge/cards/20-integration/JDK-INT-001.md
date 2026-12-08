---
schema_version: 1
id: JDK-INT-001
type: integration
title: 兑换 Saga 异常事务查询与恢复
domain: mall
tags:
- p2-fin-point-mall-002
- mall
- integration
- 代码同步
summary: 查询积压事务并按事务/节点/商品类型执行受限恢复，支持单笔、分库和定时扫描。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L508-L508
- capability-map/capability-index.yaml#L21-L21
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-fin-point-mall-002
  operation: add
  confidence: source_backed
  upstream:
  - jd-sep 管理端（源码直连）
  - DongSchedule 任务分片
  downstream:
  - Saga 主事务/执行计划/动作记录
  - 兑换订单状态
  sink_flag: pending_review
  legacy_id: p2-fin-point-mall-002
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 兑换 Saga 异常事务查询与恢复

## 定义
查询积压事务并按事务/节点/商品类型执行受限恢复，支持单笔、分库和定时扫描。

## 结构
查询积压事务并按事务/节点/商品类型执行受限恢复，支持单笔、分库和定时扫描。

ROUTE-MALL-001 增加“Saga异常恢复/积压事务/取消卡单”；能力范围仅 JD_PAY_COUPON 取消节点，不外推全商品。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L508-L508` |
