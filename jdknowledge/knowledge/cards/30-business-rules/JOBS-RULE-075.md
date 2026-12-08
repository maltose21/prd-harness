---
schema_version: 1
id: JOBS-RULE-075
type: business-rule
title: newsoa.jpos · business-rules · TR…
domain: jobs
tags:
- business-rules
- TRD-批次4-newsoa.jpos
- jobs
- newsoa.jpos:business-rules#TRD-批次4-newsoa.jpos
summary: '[TRD-批次4-newsoa.jpos] - [newsoa.jpos-R007] ActivityRuleMapper ：DMS重复pin上传后，activity rules items仍以arid+itype+strings控制同一活动规则下单pin唯一，重复发放数量写入聚合上下文(来源:TRD-2025-Q2…'
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#TRD-批次4-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:business-rules#TRD-批次4-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newsoa.jpos
  rule_type: section
  trigger: TRD-批次4-newsoa.jpos
  conclusion: '[TRD-批次4-newsoa.jpos] - [newsoa.jpos-R007] ActivityRuleMapper ：DMS重复pin上传后，activity rules items仍以arid+itype+strings控制同一活动规则下单pin唯一，重复发放数量写入聚合上下文(来源:TRD-2025-Q2…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · business-rules · TR…

## 定义
[TRD-批次4-newsoa.jpos] - [newsoa.jpos-R007] ActivityRuleMapper ：DMS重复pin上传后，activity rules items仍以arid+itype+strings控制同一活动规则下单pin唯一，重复发放数量写入聚合上下文(来源:TRD-2025-Q2…

## 结构
#### [TRD-批次4-newsoa.jpos]

- [newsoa.jpos-R007] `ActivityRuleMapper`：DMS重复pin上传后，activity_rules_items仍以arid+itype+strings控制同一活动规则下单pin唯一，重复发放数量写入聚合上下文(来源:TRD-2025-Q2-27-DMS重复pin上传,代码已验证ActivityRuleMapper,last_verified:2026-09-06)。
- [newsoa.jpos-R008] `RepeatPinTargetJpeasTasks.repeatPinDetailList`：worker处理含repeatPinDetailList的数据时需逐条发扣豆，不能把重复pin聚合后直接丢失明细(来源:TRD-2025-Q2-27-DMS重复用户需求,代码已验证RepeatPinTargetJpeasTasks,last_verified:2026-09-06)。
- [newsoa.jpos-R009] `ActivityCostBelong`：豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据(来源:TRD-2025-Q1-06-豆池成本4级,代码已验证ActivityCostBelong,last_verified:2026-09-06)。
- [newsoa.jpos-R010] TRD-2026-H1-17规则：科技收款公司主体从硬编码调整为DUCC配置，主体变更不再要求代码发布但需配置校验和回滚预案(来源:TRD-2026-H1-17-科技主体,last_verified:2026-09-06)。
- [newsoa.jpos-R011] TRD-2026-H1-15规则：活动配置简化不新增接口协议和DDL，库存缓存由活动创建链路同步刷新，并新增库存初始化告警任务(来源:TRD-2026-H1-15-活动配置简化,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#TRD-批次4-newsoa.jpos` |
