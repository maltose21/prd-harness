---
schema_version: 1
id: JDK-INT-007
type: integration
title: 定向发豆审批回调、任务生成与结果收口
domain: jobs
tags:
- p2-newsoa-jpos-004
- jobs
- integration
- 代码同步
summary: 接收定向发豆审批结果，生成发豆任务，回写明细终态并汇总批次收口。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L624-L624
- capability-map/capability-index.yaml#L73-L73
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-newsoa-jpos-004
  operation: add
  confidence: source_backed
  upstream:
  - JoySky 审批 MQ
  - target_issue_apply/detail
  downstream:
  - 既有发豆任务与京豆发放服务
  - 批次统计计数
  sink_flag: pending_review
  legacy_id: p2-newsoa-jpos-004
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 定向发豆审批回调、任务生成与结果收口

## 定义
接收定向发豆审批结果，生成发豆任务，回写明细终态并汇总批次收口。

## 结构
接收定向发豆审批结果，生成发豆任务，回写明细终态并汇总批次收口。

新增 jobs 执行路由；调度清单未接入不能当已自动启用；不与通用 newsoa 发扣退事实混写。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L624-L624` |
