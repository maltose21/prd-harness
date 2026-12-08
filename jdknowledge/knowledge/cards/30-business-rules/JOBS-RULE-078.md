---
schema_version: 1
id: JOBS-RULE-078
type: business-rule
title: 豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据
domain: jobs
tags:
- 豆池成本支持四级后
- 成本归属链路需要保留第四级部门字段并兼容老数据
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#TRD-批次4-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R009
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityCostBelong
  source: TRD-批次4
  repo: newsoa.jpos
  rule_type: rule
  trigger: TRD-批次4-newsoa.jpos
  conclusion: 豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据

## 定义
豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据

## 结构
- [newsoa.jpos-R009] `ActivityCostBelong`：豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据(来源:TRD-2025-Q1-06-豆池成本4级,代码已验证ActivityCostBelong,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#TRD-批次4-newsoa.jpos` |
