---
schema_version: 1
id: JDK-INT-006
type: integration
title: 定向发豆批次申请与明细统计
domain: finance
tags:
- p2-newadmin-jpos-004
- finance
- integration
- 代码同步
summary: 基于接口活动和名单文件创建定向发豆批次，提供审批提交、明细分页/导出及数量统计。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L602-L602
- capability-map/capability-index.yaml#L65-L65
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-newadmin-jpos-004
  operation: add
  confidence: source_backed
  upstream:
  - 运营申请人
  - 名单 Excel/JSS
  downstream:
  - JoySky
  - target_issue_apply/detail
  sink_flag: pending_review
  legacy_id: p2-newadmin-jpos-004
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 定向发豆批次申请与明细统计

## 定义
基于接口活动和名单文件创建定向发豆批次，提供审批提交、明细分页/导出及数量统计。

## 结构
基于接口活动和名单文件创建定向发豆批次，提供审批提交、明细分页/导出及数量统计。

新增“定向发豆申请/批次明细/失败名单导出”路由；operateType=扣除的执行缺口需保留待核。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L602-L602` |
