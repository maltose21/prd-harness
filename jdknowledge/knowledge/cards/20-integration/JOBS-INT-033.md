---
schema_version: 1
id: JOBS-INT-033
type: integration
title: jpos.work · capabilities · C2. MQ…
domain: jobs
tags:
- capabilities
- C2. MQ/BusinessTask 调度补偿
- jobs
- jpos.work:capabilities#C2. MQ/BusinessTask 调度补偿
summary: C2. MQ/BusinessTask 调度补偿 - 业务说明：锁定、执行并更新任务成功失败状态。 - upstream： - JPOS 定时任务 - downstream： - MQ 任务表 - 业务任务表
confidence: tentative
source_refs:
- applications/jpos.work/system_facts/capabilities.md#C2. MQ/BusinessTask 调度补偿
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jpos.work:capabilities#C2. MQ/BusinessTask 调度补偿
  legacy_type: section
  legacy_path: applications/jpos.work/system_facts/capabilities.md
  legacy_line: 17
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jpos.work
  upstream: jpos.work
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jpos.work · capabilities · C2. MQ…

## 定义
C2. MQ/BusinessTask 调度补偿 - 业务说明：锁定、执行并更新任务成功失败状态。 - upstream： - JPOS 定时任务 - downstream： - MQ 任务表 - 业务任务表

## 结构
##### C2. MQ/BusinessTask 调度补偿

- 业务说明：锁定、执行并更新任务成功失败状态。
- upstream：
- JPOS 定时任务
- downstream：
- MQ 任务表
- 业务任务表

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos.work/system_facts/capabilities.md#C2. MQ/BusinessTask 调度补偿` |
