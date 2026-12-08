---
schema_version: 1
id: JOBS-RULE-042
type: business-rule
title: jingbean-data-work · data-model ·…（3）
domain: jobs
tags:
- data-model
- TRD-批次5-jingbean-data-work
- jobs
- jingbean-data-work:data-model#TRD-批次5-jingbean-data-work
summary: '[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13统计数据模型需包含domain字段，且domain需要落库并推送到大数据表。 - TRD-其他-KSA交易流水样例包含topBusinessID、secondBusinessID、orgId、site、pointsType、ac…'
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/data-model.md#TRD-批次5-jingbean-data-work
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:data-model#TRD-批次5-jingbean-data-work
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-data-work
  rule_type: section
  trigger: TRD-批次5-jingbean-data-work
  conclusion: '[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13统计数据模型需包含domain字段，且domain需要落库并推送到大数据表。 - TRD-其他-KSA交易流水样例包含topBusinessID、secondBusinessID、orgId、site、pointsType、ac…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · data-model ·…（3）

## 定义
[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13统计数据模型需包含domain字段，且domain需要落库并推送到大数据表。 - TRD-其他-KSA交易流水样例包含topBusinessID、secondBusinessID、orgId、site、pointsType、ac…

## 结构
#### [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13统计数据模型需包含domain字段，且domain需要落库并推送到大数据表。
- TRD-其他-KSA交易流水样例包含topBusinessID、secondBusinessID、orgId、site、pointsType、accountNo和tenantId等归因字段。
- TRD-2025-Q3-19 Spark3.4升级任务清单以任务id、任务名称、任务负责人管理升级范围。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/data-model.md#TRD-批次5-jingbean-data-work` |
