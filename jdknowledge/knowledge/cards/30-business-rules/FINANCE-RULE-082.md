---
schema_version: 1
id: FINANCE-RULE-082
type: business-rule
title: 写过期任务前需先按pin/year查询已存在记录，避免expire…
domain: finance
tags:
- 写过期任务前需先按pin/year查询已存在记录
- 避免expired_task_0710唯一键冲突反复触发
- finance
- ExpiredTaskServiceImpl.queryExpiredTask
- jingbean-binlake-R010
summary: 写过期任务前需先按pin/year查询已存在记录，避免 expired task 0710 唯一键冲突反复触发
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/business-rules.md#TRD-批次5-jingbean-binlake
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake-R010
  legacy_type: rule
  legacy_path: applications/jingbean-binlake/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: ExpiredTaskServiceImpl.queryExpiredTask
  source: TRD-批次5
  repo: jingbean-binlake
  rule_type: rule
  trigger: TRD-批次5-jingbean-binlake
  conclusion: 写过期任务前需先按pin/year查询已存在记录，避免 expired task 0710 唯一键冲突反复触发
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 写过期任务前需先按pin/year查询已存在记录，避免expire…

## 定义
写过期任务前需先按pin/year查询已存在记录，避免 expired task 0710 唯一键冲突反复触发

## 结构
- [jingbean-binlake-R010] `ExpiredTaskServiceImpl.queryExpiredTask`:写过期任务前需先按pin/year查询已存在记录，避免`expired_task_0710`唯一键冲突反复触发(来源:TRD-2025-Q3-21-binlake唯一键冲突,代码已验证ExpiredTaskServiceImpl.queryExpiredTask,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/business-rules.md#TRD-批次5-jingbean-binlake` |
