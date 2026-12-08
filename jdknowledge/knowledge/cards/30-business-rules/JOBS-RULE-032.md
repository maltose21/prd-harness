---
schema_version: 1
id: JOBS-RULE-032
type: business-rule
title: 统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更…
domain: jobs
tags:
- 统计上报支持保存或更新用户统计
- domain类字段接入时应走幂等更新而非重复新增
- jobs
- UserStatisticsRpcImpl.saveOrUpdateUserStatistics
- jingbean-data-work-R007
summary: 统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/business-rules.md#TRD-批次5-jingbean-data-work
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-data-work-R007
  legacy_type: rule
  legacy_path: applications/jingbean-data-work/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: UserStatisticsRpcImpl.saveOrUpdateUserStatistics
  source: TRD-批次5
  repo: jingbean-data-work
  rule_type: rule
  trigger: TRD-批次5-jingbean-data-work
  conclusion: 统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更…

## 定义
统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增

## 结构
- [jingbean-data-work-R007] `UserStatisticsRpcImpl.saveOrUpdateUserStatistics`:统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证UserStatisticsRpcImpl.saveOrUpdateUserStatistics,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/business-rules.md#TRD-批次5-jingbean-data-work` |
