---
schema_version: 1
id: JOBS-RULE-073
type: business-rule
title: 任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行
domain: jobs
tags:
- 任务执行前会按规则过滤
- 批处理需求不能假设所有任务都会执行
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R006
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 12
  legacy_end_line: 12
  last_verified_basis: legacy_last_verified
  code_anchor: JpeasTaskServiceBaseService.ruleFilter
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行

## 定义
任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行

## 结构
- [newsoa.jpos-R006] `JpeasTaskServiceBaseService.ruleFilter`：任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#业务规则要点` |
