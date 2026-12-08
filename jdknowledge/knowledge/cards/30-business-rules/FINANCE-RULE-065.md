---
schema_version: 1
id: FINANCE-RULE-065
type: business-rule
title: jifen-soa · data-model · TRD-批次5-…
domain: finance
tags:
- data-model
- TRD-批次5-jifen-soa
- finance
- jifen-soa:data-model#TRD-批次5-jifen-soa
summary: '[TRD-批次5-jifen-soa] - TRD-2025-Q1-10兑换明细查询维度包含originType、pin、startDate、endDate、page和pageSize，用于追溯积分转京豆记录。 - TRD-2025-Q2-7过期查询需按pin、startDate、endDate组织请求，返回过期明细…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/data-model.md#TRD-批次5-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:data-model#TRD-批次5-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 27
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jifen-soa
  rule_type: section
  trigger: TRD-批次5-jifen-soa
  conclusion: '[TRD-批次5-jifen-soa] - TRD-2025-Q1-10兑换明细查询维度包含originType、pin、startDate、endDate、page和pageSize，用于追溯积分转京豆记录。 -
    TRD-2025-Q2-7过期查询需按pin、startDate、endDate组织请求，返回过期明细…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · data-model · TRD-批次5-…

## 定义
[TRD-批次5-jifen-soa] - TRD-2025-Q1-10兑换明细查询维度包含originType、pin、startDate、endDate、page和pageSize，用于追溯积分转京豆记录。 - TRD-2025-Q2-7过期查询需按pin、startDate、endDate组织请求，返回过期明细…

## 结构
#### [TRD-批次5-jifen-soa]

- TRD-2025-Q1-10兑换明细查询维度包含originType、pin、startDate、endDate、page和pageSize，用于追溯积分转京豆记录。
- TRD-2025-Q2-7过期查询需按pin、startDate、endDate组织请求，返回过期明细或未来到期汇总。
- TRD-2026-H2-4预警agent样例出参包含activity、pool、followers、dayStats四组对象，字段包括activityId、businessId、thresholdNum、balance和expendSum。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#TRD-批次5-jifen-soa` |
