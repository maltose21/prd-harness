---
schema_version: 1
id: JOBS-INT-059
type: integration
title: points-expire · events · TRD-批次5-…
domain: jobs
tags:
- events
- TRD-批次5-points-expire
- jobs
- points-expire:events#TRD-批次5-points-expire
summary: '[TRD-批次5-points-expire] - TRD-2025-Q1-02过期扣减任务在线程池中处理多个pin，日志需保留每个pin的request用于追溯。 - TRD-2026-H1-16过期推送事件分APP、短信、AI外呼三类渠道，消息生成前先命中策略。
  - TRD-其他-首航过期提醒通过 expireJ…'
confidence: tentative
source_refs:
- applications/points-expire/system_facts/events.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:events#TRD-批次5-points-expire
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/events.md
  legacy_line: 13
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: points-expire
  upstream: points-expire
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# points-expire · events · TRD-批次5-…

## 定义
[TRD-批次5-points-expire] - TRD-2025-Q1-02过期扣减任务在线程池中处理多个pin，日志需保留每个pin的request用于追溯。 - TRD-2026-H1-16过期推送事件分APP、短信、AI外呼三类渠道，消息生成前先命中策略。 - TRD-其他-首航过期提醒通过 expireJ…

## 结构
#### [TRD-批次5-points-expire]

- TRD-2025-Q1-02过期扣减任务在线程池中处理多个pin，日志需保留每个pin的request用于追溯。
- TRD-2026-H1-16过期推送事件分APP、短信、AI外呼三类渠道，消息生成前先命中策略。
- TRD-其他-首航过期提醒通过`expireJpeasPushMessageV2`相关MQ配置发送过期提醒短信，`invalidDay=6`表示提前提醒窗口。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/events.md#TRD-批次5-points-expire` |
