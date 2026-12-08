---
schema_version: 1
id: FINANCE-RULE-276
type: business-rule
title: pop-bean · data-model · TRD-批次4-p…
domain: finance
tags:
- data-model
- TRD-批次4-pop-bean
- finance
- pop-bean:data-model#TRD-批次4-pop-bean
summary: '[TRD-批次4-pop-bean] - TRD-2025-其他-pop切ducc数据事实：ducc.properties包含ducc.app、ducc.uri、ducc.resourceName三类核心配置项，环境区分pre/prod。
  - TRD-2025-其他-pop大表治理数据事实：ES流水和DB流水是两个治…'
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/data-model.md#TRD-批次4-pop-bean
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean:data-model#TRD-批次4-pop-bean
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 23
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: pop-bean
  rule_type: section
  trigger: TRD-批次4-pop-bean
  conclusion: '[TRD-批次4-pop-bean] - TRD-2025-其他-pop切ducc数据事实：ducc.properties包含ducc.app、ducc.uri、ducc.resourceName三类核心配置项，环境区分pre/prod。
    - TRD-2025-其他-pop大表治理数据事实：ES流水和DB流水是两个治…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · data-model · TRD-批次4-p…

## 定义
[TRD-批次4-pop-bean] - TRD-2025-其他-pop切ducc数据事实：ducc.properties包含ducc.app、ducc.uri、ducc.resourceName三类核心配置项，环境区分pre/prod。 - TRD-2025-其他-pop大表治理数据事实：ES流水和DB流水是两个治…

## 结构
#### [TRD-批次4-pop-bean]

- TRD-2025-其他-pop切ducc数据事实：ducc.properties包含ducc.app、ducc.uri、ducc.resourceName三类核心配置项，环境区分pre/prod。
- TRD-2025-其他-pop大表治理数据事实：ES流水和DB流水是两个治理对象，清理动作和告警key应分开。
- TRD-2025-其他-pop大表治理数据事实：计划维度统计以planId为入口，calEsDetailByPlanId可作为ES统计锚点。
- TRD-2025-其他-pop监控治理数据事实：发豆MQ告警需带remainNum、clientInfo、sendBean等排障字段。
- TRD-2026-H2-14数据事实：用户中心下线相关依赖未在目标仓形成稳定字段，PRD中不得补造用户中心表结构。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/data-model.md#TRD-批次4-pop-bean` |
