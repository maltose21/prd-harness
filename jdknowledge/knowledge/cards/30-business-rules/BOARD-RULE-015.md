---
schema_version: 1
id: BOARD-RULE-015
type: business-rule
title: 活动收支明细分页查询，页面不能一次拉全量
domain: board
tags:
- 活动收支明细分页查询
- 页面不能一次拉全量
- 看板
- 数据看板
- 报表
- 发豆量
- 回收量
- UV
summary: 活动收支明细分页查询，页面不能一次拉全量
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
  legacy_id: jpos-board-R002
  legacy_type: rule
  legacy_path: applications/jpos-board/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityIncomeExpendStatController.queryByPage
  source: code
  repo: jpos-board
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 活动收支明细分页查询，页面不能一次拉全量
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动收支明细分页查询，页面不能一次拉全量

## 定义
活动收支明细分页查询，页面不能一次拉全量

## 结构
- [jpos-board-R002] `ActivityIncomeExpendStatController.queryByPage`：活动收支明细分页查询，页面不能一次拉全量(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/business-rules.md#业务规则要点` |
