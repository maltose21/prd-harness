---
schema_version: 1
id: FINANCE-INT-102
type: integration
title: pop-bean · capabilities · C2. 商家京…
domain: finance
tags:
- capabilities
- C2. 商家京豆日统计与补偿
- finance
- pop-bean:capabilities#C2. 商家京豆日统计与补偿
summary: C2. 商家京豆日统计与补偿 - 业务说明：按日生成商家京豆消耗、回收数据，并提供过期明细清理与指定日期重刷。 - upstream： - 报表/运营核对任务 - downstream： - 商家京豆流水与计划表
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/capabilities.md#C2. 商家京豆日统计与补偿
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean:capabilities#C2. 商家京豆日统计与补偿
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/capabilities.md
  legacy_line: 18
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean
  upstream: pop-bean
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · capabilities · C2. 商家京…

## 定义
C2. 商家京豆日统计与补偿 - 业务说明：按日生成商家京豆消耗、回收数据，并提供过期明细清理与指定日期重刷。 - upstream： - 报表/运营核对任务 - downstream： - 商家京豆流水与计划表

## 结构
##### C2. 商家京豆日统计与补偿

- 业务说明：按日生成商家京豆消耗、回收数据，并提供过期明细清理与指定日期重刷。
- upstream：
- 报表/运营核对任务
- downstream：
- 商家京豆流水与计划表

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/capabilities.md#C2. 商家京豆日统计与补偿` |
