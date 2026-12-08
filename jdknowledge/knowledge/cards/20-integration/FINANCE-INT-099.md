---
schema_version: 1
id: FINANCE-INT-099
type: integration
title: pop-bean-man · responsibilities ·…（4）
domain: finance
tags:
- responsibilities
- TRD-批次4-pop-bean-man
- finance
- pop-bean-man:responsibilities#TRD-批次4-pop-bean-man
summary: '[TRD-批次4-pop-bean-man] - TRD-2025-其他-pop切ducc职责：pop-bean-man负责配置可视化、预发/生产校验和切换状态确认。 - TRD-2025-其他-pop大表治理职责：pop-bean-man负责让运营看到计划级清理与统计口径，不承担底层ES/DB清理执行语义。
  - T…'
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/responsibilities.md#TRD-批次4-pop-bean-man
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean-man:responsibilities#TRD-批次4-pop-bean-man
  legacy_type: section
  legacy_path: applications/pop-bean-man/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: pop-bean-man
  upstream: pop-bean-man
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# pop-bean-man · responsibilities ·…（4）

## 定义
[TRD-批次4-pop-bean-man] - TRD-2025-其他-pop切ducc职责：pop-bean-man负责配置可视化、预发/生产校验和切换状态确认。 - TRD-2025-其他-pop大表治理职责：pop-bean-man负责让运营看到计划级清理与统计口径，不承担底层ES/DB清理执行语义。 - T…

## 结构
#### [TRD-批次4-pop-bean-man]

- TRD-2025-其他-pop切ducc职责：pop-bean-man负责配置可视化、预发/生产校验和切换状态确认。
- TRD-2025-其他-pop大表治理职责：pop-bean-man负责让运营看到计划级清理与统计口径，不承担底层ES/DB清理执行语义。
- TRD-2025-其他-pop监控治理职责：pop-bean-man负责监控治理的人机界面与工单反馈，核心报警仍由pop-bean触发。
- TRD-2026-H2-14职责：pop-bean-man负责管理端老用户中心依赖排查和改造验收记录。
- TRD-批次4职责：涉及商户余额、发豆MQ、流水删除的事实必须回链pop-bean，管理端只写操作入口和风险提示。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/responsibilities.md#TRD-批次4-pop-bean-man` |
