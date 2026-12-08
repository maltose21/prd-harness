---
schema_version: 1
id: BOARD-RULE-023
type: business-rule
title: 活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当…
domain: board
tags:
- 活动收支趋势默认支持近7天视图
- 过期/洗豆统计看板不能把离线月报当作短期趋势
- 数据看板
- 报表
- 发豆量
- 回收量
- UV
- 活跃
summary: 活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当作短期趋势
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
  legacy_id: jpos-board-R008
  legacy_type: rule
  legacy_path: applications/jpos-board/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityIncomeExpendStatController.query7Days
  source: TRD-批次5
  repo: jpos-board
  rule_type: rule
  trigger: TRD-批次5-jpos-board
  conclusion: 活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当作短期趋势
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当…

## 定义
活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当作短期趋势

## 结构
- [jpos-board-R008] `ActivityIncomeExpendStatController.query7Days`:活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当作短期趋势(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证ActivityIncomeExpendStatController.query7Days,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/business-rules.md#TRD-批次5-jpos-board` |
