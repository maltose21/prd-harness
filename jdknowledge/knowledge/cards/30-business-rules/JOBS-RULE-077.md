---
schema_version: 1
id: JOBS-RULE-077
type: business-rule
title: worker处理含repeatPinDetailList的数据时需…
domain: jobs
tags:
- worker处理含repeatPinDetailList的数据时需逐条发扣豆
- 不能把重复pin聚合后直接丢失明细
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- 调度
summary: worker处理含repeatPinDetailList的数据时需逐条发扣豆，不能把重复pin聚合后直接丢失明细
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
  legacy_id: newsoa.jpos-R008
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: RepeatPinTargetJpeasTasks.repeatPinDetailList
  source: TRD-批次4
  repo: newsoa.jpos
  rule_type: rule
  trigger: TRD-批次4-newsoa.jpos
  conclusion: worker处理含repeatPinDetailList的数据时需逐条发扣豆，不能把重复pin聚合后直接丢失明细
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# worker处理含repeatPinDetailList的数据时需…

## 定义
worker处理含repeatPinDetailList的数据时需逐条发扣豆，不能把重复pin聚合后直接丢失明细

## 结构
- [newsoa.jpos-R008] `RepeatPinTargetJpeasTasks.repeatPinDetailList`：worker处理含repeatPinDetailList的数据时需逐条发扣豆，不能把重复pin聚合后直接丢失明细(来源:TRD-2025-Q2-27-DMS重复用户需求,代码已验证RepeatPinTargetJpeasTasks,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#TRD-批次4-newsoa.jpos` |
