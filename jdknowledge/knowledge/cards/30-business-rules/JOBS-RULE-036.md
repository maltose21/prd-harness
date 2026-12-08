---
schema_version: 1
id: JOBS-RULE-036
type: business-rule
title: 统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗…
domain: jobs
tags:
- 统计消息进入处理前会做时间过滤
- 回跑或Spark升级时需明确过滤窗口以免漏算历史流水
- jobs
- IncomeExpendMqListener.checkFilterIncomeExpendMq
- jingbean-data-work-R011
summary: 统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗口以免漏算历史流水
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
  legacy_id: jingbean-data-work-R011
  legacy_type: rule
  legacy_path: applications/jingbean-data-work/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: IncomeExpendMqListener.checkFilterIncomeExpendMq
  source: TRD-批次5
  repo: jingbean-data-work
  rule_type: rule
  trigger: TRD-批次5-jingbean-data-work
  conclusion: 统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗口以免漏算历史流水
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗…

## 定义
统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗口以免漏算历史流水

## 结构
- [jingbean-data-work-R011] `IncomeExpendMqListener.checkFilterIncomeExpendMq`:统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗口以免漏算历史流水(来源:TRD-2025-Q3-19-大数据升级,代码已验证IncomeExpendMqListener.checkFilterIncomeExpendMq,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/business-rules.md#TRD-批次5-jingbean-data-work` |
