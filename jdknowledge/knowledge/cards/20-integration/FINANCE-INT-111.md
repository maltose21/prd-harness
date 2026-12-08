---
schema_version: 1
id: FINANCE-INT-111
type: integration
title: pop-bean · responsibilities · TRD…
domain: finance
tags:
- responsibilities
- TRD-批次4-pop-bean
- finance
- pop-bean:responsibilities#TRD-批次4-pop-bean
summary: '[TRD-批次4-pop-bean] - TRD-2025-其他-pop切ducc职责：pop-bean负责核心服务配置读取和业务开关生效，切换前需比对dbconfig与DUCC字段数。 - TRD-2025-其他-pop大表治理职责：pop-bean负责计划维度发豆明细在ES/DB中的统计和历史明细清理。
  - TR…'
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/responsibilities.md#TRD-批次4-pop-bean
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean:responsibilities#TRD-批次4-pop-bean
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: pop-bean
  upstream: pop-bean
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · responsibilities · TRD…

## 定义
[TRD-批次4-pop-bean] - TRD-2025-其他-pop切ducc职责：pop-bean负责核心服务配置读取和业务开关生效，切换前需比对dbconfig与DUCC字段数。 - TRD-2025-其他-pop大表治理职责：pop-bean负责计划维度发豆明细在ES/DB中的统计和历史明细清理。 - TR…

## 结构
#### [TRD-批次4-pop-bean]

- TRD-2025-其他-pop切ducc职责：pop-bean负责核心服务配置读取和业务开关生效，切换前需比对dbconfig与DUCC字段数。
- TRD-2025-其他-pop大表治理职责：pop-bean负责计划维度发豆明细在ES/DB中的统计和历史明细清理。
- TRD-2025-其他-pop监控治理职责：pop-bean负责发豆、扣豆、MQ发送和余额回滚的业务监控，不把监控治理只当成发布检查。
- TRD-2026-H2-14职责：pop-bean负责识别用户中心下线对核心发豆/风控链路的调用影响，找不到代码锚点时需在PRD中列[需确认]。
- TRD-批次4职责：pop-bean-man只承接管理操作，核心资金/流水处理仍以pop-bean服务事实为准。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/responsibilities.md#TRD-批次4-pop-bean` |
