---
schema_version: 1
id: BOARD-RULE-021
type: business-rule
title: jpos-board · business-rules · TRD…
domain: board
tags:
- business-rules
- TRD-批次5-jpos-board
- board
- jpos-board:business-rules#TRD-批次5-jpos-board
summary: '[TRD-批次5-jpos-board] - [jpos-board-R007] ActivityIncomeExpendStatController.queryByPage :活动收支统计明细必须分页查询，domain维度接入后不能一次性拉全量数据(来源:TRD-2025-Q2-13-数据统计支持domain,代码…'
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/business-rules.md#TRD-批次5-jpos-board
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board:business-rules#TRD-批次5-jpos-board
  legacy_type: section
  legacy_path: applications/jpos-board/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jpos-board
  rule_type: section
  trigger: TRD-批次5-jpos-board
  conclusion: '[TRD-批次5-jpos-board] - [jpos-board-R007] ActivityIncomeExpendStatController.queryByPage :活动收支统计明细必须分页查询，domain维度接入后不能一次性拉全量数据(来源:TRD-2025-Q2-13-数据统计支持domain,代码…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jpos-board · business-rules · TRD…

## 定义
[TRD-批次5-jpos-board] - [jpos-board-R007] ActivityIncomeExpendStatController.queryByPage :活动收支统计明细必须分页查询，domain维度接入后不能一次性拉全量数据(来源:TRD-2025-Q2-13-数据统计支持domain,代码…

## 结构
#### [TRD-批次5-jpos-board]

- [jpos-board-R007] `ActivityIncomeExpendStatController.queryByPage`:活动收支统计明细必须分页查询，domain维度接入后不能一次性拉全量数据(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证ActivityIncomeExpendStatController.queryByPage,last_verified:2026-09-06)。
- [jpos-board-R008] `ActivityIncomeExpendStatController.query7Days`:活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当作短期趋势(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证ActivityIncomeExpendStatController.query7Days,last_verified:2026-09-06)。
- [jpos-board-R009] `RealTimeDataController.queryRealTime`:实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计查询(来源:TRD-2026-H1-11-慢SQL优化,代码已验证RealTimeDataController.queryRealTime,last_verified:2026-09-06)。
- [jpos-board-R010] `JingBeanBusinessController.queryByPage`:京豆业务统计列表按日期倒序分页，domain维度加入后仍需走分页查询避免大范围慢查(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证JingBeanBusinessController.queryByPage,last_verified:2026-09-06)。
- [jpos-board-R011] `JingBeanBusinessController.querySum`:统计汇总按pin、activityId或statType分支求和，PRD要说明domain维度是否进入汇总条件(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证JingBeanBusinessController.querySum,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/business-rules.md#TRD-批次5-jpos-board` |
