---
schema_version: 1
id: BOARD-RULE-016
type: business-rule
title: 活动状态有总数查询，状态卡片与明细列表可分开取数
domain: board
tags:
- 活动状态有总数查询
- 状态卡片与明细列表可分开取数
- 看板
- 数据看板
- 报表
- 发豆量
- 回收量
- UV
summary: 活动状态有总数查询，状态卡片与明细列表可分开取数
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board-R003
  legacy_type: rule
  legacy_path: applications/jpos-board/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityStatusController.querySum
  source: code
  repo: jpos-board
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 活动状态有总数查询，状态卡片与明细列表可分开取数
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动状态有总数查询，状态卡片与明细列表可分开取数

## 定义
活动状态有总数查询，状态卡片与明细列表可分开取数

## 结构
- [jpos-board-R003] `ActivityStatusController.querySum`：活动状态有总数查询，状态卡片与明细列表可分开取数(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/business-rules.md#业务规则要点` |
