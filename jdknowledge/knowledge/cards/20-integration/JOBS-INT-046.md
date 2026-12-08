---
schema_version: 1
id: JOBS-INT-046
type: integration
title: newsoa.jpos · events · TRD-批次4-ne…
domain: jobs
tags:
- events
- TRD-批次4-newsoa.jpos
- jobs
- newsoa.jpos:events#TRD-批次4-newsoa.jpos
summary: '[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-06事件事实：四级成本字段变更会影响plumber bdm jdr sch jpos activity cost belong调度任务和bdm/fdm两张HIVE表。
  - TRD-2025-Q2-27事件事实：重复pin上传链路从文件解析进入活动…'
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/events.md#TRD-批次4-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:events#TRD-批次4-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 13
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newsoa.jpos
  upstream: newsoa.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · events · TRD-批次4-ne…

## 定义
[TRD-批次4-newsoa.jpos] - TRD-2025-Q1-06事件事实：四级成本字段变更会影响plumber bdm jdr sch jpos activity cost belong调度任务和bdm/fdm两张HIVE表。 - TRD-2025-Q2-27事件事实：重复pin上传链路从文件解析进入活动…

## 结构
#### [TRD-批次4-newsoa.jpos]

- TRD-2025-Q1-06事件事实：四级成本字段变更会影响plumber_bdm_jdr_sch_jpos_activity_cost_belong调度任务和bdm/fdm两张HIVE表。
- TRD-2025-Q2-27事件事实：重复pin上传链路从文件解析进入活动提交，再进入规则明细和worker发扣豆处理。
- TRD-2025-Q4事件事实：类目缓存同步依赖数据订阅任务，PRD评审需确认运营后台与缓存消费方的真实边界。
- TRD-2026-H1-15事件事实：新增库存初始化告警worker只做扫描和告警，不直接补写业务库存。
- TRD-2026-H1-17事件事实：科技主体变更通过DUCC发布生效，事件类型是配置变更而非代码发布。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#TRD-批次4-newsoa.jpos` |
