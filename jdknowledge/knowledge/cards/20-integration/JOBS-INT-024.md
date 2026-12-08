---
schema_version: 1
id: JOBS-INT-024
type: integration
title: jingbean.dataBack.worker · capabi…（2）
domain: jobs
tags:
- capabilities
- C1. 京豆数据回刷补偿任务
- jobs
- jingbean.dataBack.worker:capabilities#C1. 京豆数据回刷补偿任务
summary: C1. 京豆数据回刷补偿任务 - 业务说明：对失败/锁定/同步异常的京豆数据任务进行查询、解锁、重置和重跑。 - upstream： - 运维/定时调度 - downstream： - 任务表 - MQ 发送链路 - 交易明细库
confidence: tentative
source_refs:
- applications/jingbean.dataBack.worker/system_facts/capabilities.md#C1. 京豆数据回刷补偿任务
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean.dataBack.worker:capabilities#C1. 京豆数据回刷补偿任务
  legacy_type: section
  legacy_path: applications/jingbean.dataBack.worker/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean.dataBack.worker
  upstream: jingbean.dataBack.worker
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean.dataBack.worker · capabi…（2）

## 定义
C1. 京豆数据回刷补偿任务 - 业务说明：对失败/锁定/同步异常的京豆数据任务进行查询、解锁、重置和重跑。 - upstream： - 运维/定时调度 - downstream： - 任务表 - MQ 发送链路 - 交易明细库

## 结构
##### C1. 京豆数据回刷补偿任务

- 业务说明：对失败/锁定/同步异常的京豆数据任务进行查询、解锁、重置和重跑。
- upstream：
- 运维/定时调度
- downstream：
- 任务表
- MQ 发送链路
- 交易明细库

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean.dataBack.worker/system_facts/capabilities.md#C1. 京豆数据回刷补偿任务` |
