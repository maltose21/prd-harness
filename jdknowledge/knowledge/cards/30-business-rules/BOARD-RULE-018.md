---
schema_version: 1
id: BOARD-RULE-018
type: business-rule
title: 京豆业务统计支持分页
domain: board
tags:
- 京豆业务统计支持分页
- 看板
- 数据看板
- 报表
- 发豆量
- 回收量
- UV
- 活跃
summary: 京豆业务统计支持分页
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
  legacy_id: jpos-board-R005
  legacy_type: rule
  legacy_path: applications/jpos-board/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanBusinessController.queryByPage
  source: code
  repo: jpos-board
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 京豆业务统计支持分页
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 京豆业务统计支持分页

## 定义
京豆业务统计支持分页

## 结构
- [jpos-board-R005] `JingBeanBusinessController.queryByPage`：京豆业务统计支持分页(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/business-rules.md#业务规则要点` |
