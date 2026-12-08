---
schema_version: 1
id: BOARD-RULE-024
type: business-rule
title: 实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计…
domain: board
tags:
- 实时数据存在独立查询入口
- 慢SQL优化后仍需区分实时查询和离线统计查询
- 看板
- 数据看板
- 报表
- 发豆量
- 回收量
- UV
summary: 实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计查询
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/business-rules.md#TRD-批次5-jpos-board
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board-R009
  legacy_type: rule
  legacy_path: applications/jpos-board/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: RealTimeDataController.queryRealTime
  source: TRD-批次5
  repo: jpos-board
  rule_type: rule
  trigger: TRD-批次5-jpos-board
  conclusion: 实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计查询
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计…

## 定义
实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计查询

## 结构
- [jpos-board-R009] `RealTimeDataController.queryRealTime`:实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计查询(来源:TRD-2026-H1-11-慢SQL优化,代码已验证RealTimeDataController.queryRealTime,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/business-rules.md#TRD-批次5-jpos-board` |
