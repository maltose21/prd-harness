---
schema_version: 1
id: FINANCE-INT-082
type: integration
title: newadmin.jpos · events · TRD-批次4-…
domain: finance
tags:
- events
- TRD-批次4-newadmin.jpos
- finance
- newadmin.jpos:events#TRD-批次4-newadmin.jpos
summary: '[TRD-批次4-newadmin.jpos] - TRD-2025-Q2-27事件事实：上传Excel后先写OSS文件，再由活动提交读取pin列表并生成规则明细，重复pin明细随活动规则进入后续worker。 - TRD-2026-H1-10事件事实：DMS查询优化发布依赖各机房单台观察和查询监控截图，不涉及新增M…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/events.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:events#TRD-批次4-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/events.md
  legacy_line: 13
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newadmin.jpos
  upstream: newadmin.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · events · TRD-批次4-…

## 定义
[TRD-批次4-newadmin.jpos] - TRD-2025-Q2-27事件事实：上传Excel后先写OSS文件，再由活动提交读取pin列表并生成规则明细，重复pin明细随活动规则进入后续worker。 - TRD-2026-H1-10事件事实：DMS查询优化发布依赖各机房单台观察和查询监控截图，不涉及新增M…

## 结构
#### [TRD-批次4-newadmin.jpos]

- TRD-2025-Q2-27事件事实：上传Excel后先写OSS文件，再由活动提交读取pin列表并生成规则明细，重复pin明细随活动规则进入后续worker。
- TRD-2026-H1-10事件事实：DMS查询优化发布依赖各机房单台观察和查询监控截图，不涉及新增MQ或写库事件。
- TRD-2026-H1-21事件事实：选择MKT编号触发/mkt/getMktTasks查询子任务，再把taskId和费效字段随活动创建提交。
- TRD-2025-Q1-24事件事实：权限治理事件来自长安任务单，运营后台需按任务向导、权限系统、敏感API三类链路验收。
- TRD-2025-Q1-06事件事实：四级成本上线影响数据调度任务plumber_bdm_jdr_sch_jpos_activity_cost_belong，前台字段变更需同步数仓消费方。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/events.md#TRD-批次4-newadmin.jpos` |
