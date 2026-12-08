---
schema_version: 1
id: FINANCE-INT-073
type: integration
title: marketingbeans · responsibilities…（5）
domain: finance
tags:
- responsibilities
- TRD-批次4-marketingbeans
- finance
- marketingbeans:responsibilities#TRD-批次4-marketingbeans
summary: '[TRD-批次4-marketingbeans] - TRD-2025-Q1-04职责边界：本应用负责商业化积分扣豆任务落表、worker执行和用户统计旁路更新，统计死锁不得反向归因到主扣豆任务表。 - TRD-2025-Q2-28职责边界：本应用负责PLUS营销豆回滚积压处理、卡任务问题数据识别、扣除/回滚扩容和过…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/responsibilities.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:responsibilities#TRD-批次4-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/responsibilities.md
  legacy_line: 31
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · responsibilities…（5）

## 定义
[TRD-批次4-marketingbeans] - TRD-2025-Q1-04职责边界：本应用负责商业化积分扣豆任务落表、worker执行和用户统计旁路更新，统计死锁不得反向归因到主扣豆任务表。 - TRD-2025-Q2-28职责边界：本应用负责PLUS营销豆回滚积压处理、卡任务问题数据识别、扣除/回滚扩容和过…

## 结构
#### [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04职责边界：本应用负责商业化积分扣豆任务落表、worker执行和用户统计旁路更新，统计死锁不得反向归因到主扣豆任务表。
- TRD-2025-Q2-28职责边界：本应用负责PLUS营销豆回滚积压处理、卡任务问题数据识别、扣除/回滚扩容和过期worker提速。
- TRD-2025-Q4职责边界：单库扣除异常由本应用在营销豆扣除异步流水任务中保护并发一致性，失败后依赖任务重试和日志排查。
- TRD-2026-H1-4职责边界：营销豆worker接入DongSchedule后，本应用仍负责业务执行逻辑，调度平台只负责触发与编排。
- TRD-2026-H2-20职责边界：13→12迁移只处理营销豆账号/明细主库到历史库，外部用户可见流水和jingbean.dataBack.worker不在本次责任范围。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/responsibilities.md#TRD-批次4-marketingbeans` |
