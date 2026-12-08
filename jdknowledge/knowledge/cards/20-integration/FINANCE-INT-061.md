---
schema_version: 1
id: FINANCE-INT-061
type: integration
title: marketingbeans · capabilities · T…（2）
domain: finance
tags:
- capabilities
- TRD-批次4-marketingbeans
- finance
- marketingbeans:capabilities#TRD-批次4-marketingbeans
summary: '[TRD-批次4-marketingbeans] - TRD-2025-Q1-04沉淀能力：扣豆接口写入marketing detail task，后续由营销豆worker消费并物理删除，提供“请求入账+异步执行”能力边界。
  - TRD-2025-Q2-28沉淀能力：营销豆回滚/扣除积压治理按任务表、问题数据、扩容、…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/capabilities.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:capabilities#TRD-批次4-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/capabilities.md
  legacy_line: 44
  legacy_end_line: 51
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

# marketingbeans · capabilities · T…（2）

## 定义
[TRD-批次4-marketingbeans] - TRD-2025-Q1-04沉淀能力：扣豆接口写入marketing detail task，后续由营销豆worker消费并物理删除，提供“请求入账+异步执行”能力边界。 - TRD-2025-Q2-28沉淀能力：营销豆回滚/扣除积压治理按任务表、问题数据、扩容、…

## 结构
#### [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04沉淀能力：扣豆接口写入marketing_detail_task，后续由营销豆worker消费并物理删除，提供“请求入账+异步执行”能力边界。
- TRD-2025-Q2-28沉淀能力：营销豆回滚/扣除积压治理按任务表、问题数据、扩容、压测和过期提速统一看，不再把Q2七篇拆成相互独立能力。
- TRD-2026-H1-4沉淀能力：营销豆worker从蓝胖子迁到DongSchedule后，任务触发归调度平台，PRD需写清灰度、停启和回滚策略。
- TRD-2026-H1-8沉淀能力：work带量压测要求把扣除、回滚、过期任务的吞吐和数据库连接池作为上线前容量口径。
- TRD-2026-H2-20沉淀能力：归档迁移支持DUCC热加载migrateMonthAgo、migrateLimitSize、migrateTimeInterval和migrateStopSwitch四类操作开关。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/capabilities.md#TRD-批次4-marketingbeans` |
