---
schema_version: 1
id: FINANCE-RULE-089
type: business-rule
title: jingbean-binlake · data-model · T…
domain: finance
tags:
- data-model
- TRD-批次5-jingbean-binlake
- finance
- jingbean-binlake:data-model#TRD-批次5-jingbean-binlake
summary: '[TRD-批次5-jingbean-binlake] - TRD-2025-Q3-21 expired task 0710 包含id、pin、years、create date等字段，唯一索引为 uniq pin years(pin,years)
  。 - TRD-2025-Q2-7过期通知binlake消息来自近30…'
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/data-model.md#TRD-批次5-jingbean-binlake
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake:data-model#TRD-批次5-jingbean-binlake
  legacy_type: section
  legacy_path: applications/jingbean-binlake/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-binlake
  rule_type: section
  trigger: TRD-批次5-jingbean-binlake
  conclusion: '[TRD-批次5-jingbean-binlake] - TRD-2025-Q3-21 expired task 0710 包含id、pin、years、create date等字段，唯一索引为 uniq pin
    years(pin,years) 。 - TRD-2025-Q2-7过期通知binlake消息来自近30…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-binlake · data-model · T…

## 定义
[TRD-批次5-jingbean-binlake] - TRD-2025-Q3-21 expired task 0710 包含id、pin、years、create date等字段，唯一索引为 uniq pin years(pin,years) 。 - TRD-2025-Q2-7过期通知binlake消息来自近30…

## 结构
#### [TRD-批次5-jingbean-binlake]

- TRD-2025-Q3-21`expired_task_0710`包含id、pin、years、create_date等字段，唯一索引为`uniq_pin_years(pin,years)`。
- TRD-2025-Q2-7过期通知binlake消息来自近30天过期营销豆新数据表，消息中可能包含insert和delete变更。
- TRD-其他-010日志留痕要求日志字段至少能区分接口名、入参、返回码、异常和调用耗时，便于后续分割解析。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/data-model.md#TRD-批次5-jingbean-binlake` |
