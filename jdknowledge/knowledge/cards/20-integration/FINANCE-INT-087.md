---
schema_version: 1
id: FINANCE-INT-087
type: integration
title: newadmin.jpos · responsibilities…（4）
domain: finance
tags:
- responsibilities
- TRD-批次4-newadmin.jpos
- finance
- newadmin.jpos:responsibilities#TRD-批次4-newadmin.jpos
summary: '[TRD-批次4-newadmin.jpos] - TRD-2025-Q2-27职责：newadmin负责上传页面、pin解析、重复pin提示/允许开关和活动提交参数组装。 - TRD-2025-Q1-06职责：newadmin负责四级成本在活动创建/提交流程中的前端输入和服务层传递，不单独承担成本数仓调度。
  - T…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/responsibilities.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:responsibilities#TRD-批次4-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 29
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

# newadmin.jpos · responsibilities…（4）

## 定义
[TRD-批次4-newadmin.jpos] - TRD-2025-Q2-27职责：newadmin负责上传页面、pin解析、重复pin提示/允许开关和活动提交参数组装。 - TRD-2025-Q1-06职责：newadmin负责四级成本在活动创建/提交流程中的前端输入和服务层传递，不单独承担成本数仓调度。 - T…

## 结构
#### [TRD-批次4-newadmin.jpos]

- TRD-2025-Q2-27职责：newadmin负责上传页面、pin解析、重复pin提示/允许开关和活动提交参数组装。
- TRD-2025-Q1-06职责：newadmin负责四级成本在活动创建/提交流程中的前端输入和服务层传递，不单独承担成本数仓调度。
- TRD-2026-H1-21职责：newadmin负责MKT编号子任务下拉、UMC选项和三级费效展示，项目管控接口为外部依赖。
- TRD-2026-H1-10职责：newadmin负责运营查询入口和pointsBusinessConfigMaps积分类型选择，不提供底层京豆余额服务。
- TRD-2025-Q1-24职责：newadmin负责运营后台权限校验和工单治理落地，PRD需把页面权限与敏感API鉴权分开描述。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/responsibilities.md#TRD-批次4-newadmin.jpos` |
