---
schema_version: 1
id: FINANCE-RULE-228
type: business-rule
title: newadmin.jpos · common-risks · TR…
domain: finance
tags:
- common-risks
- TRD-批次4-newadmin.jpos
- finance
- newadmin.jpos:common-risks#TRD-批次4-newadmin.jpos
summary: '[TRD-批次4-newadmin.jpos] - TRD-2025-Q2-27风险：重复pin只应在DMS定向上传指定入口放开，误改通用validationPinListEnhance会影响其他文件上传场景。 - TRD-2025-Q2-27风险：重复pin若未聚合，activity
  rules items唯一约束…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/common-risks.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:common-risks#TRD-批次4-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/common-risks.md
  legacy_line: 17
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newadmin.jpos
  rule_type: section
  trigger: TRD-批次4-newadmin.jpos
  conclusion: '[TRD-批次4-newadmin.jpos] - TRD-2025-Q2-27风险：重复pin只应在DMS定向上传指定入口放开，误改通用validationPinListEnhance会影响其他文件上传场景。 -
    TRD-2025-Q2-27风险：重复pin若未聚合，activity rules items唯一约束…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · common-risks · TR…

## 定义
[TRD-批次4-newadmin.jpos] - TRD-2025-Q2-27风险：重复pin只应在DMS定向上传指定入口放开，误改通用validationPinListEnhance会影响其他文件上传场景。 - TRD-2025-Q2-27风险：重复pin若未聚合，activity rules items唯一约束…

## 结构
#### [TRD-批次4-newadmin.jpos]

- TRD-2025-Q2-27风险：重复pin只应在DMS定向上传指定入口放开，误改通用validationPinListEnhance会影响其他文件上传场景。
- TRD-2025-Q2-27风险：重复pin若未聚合，activity_rules_items唯一约束和worker逐条发扣豆会出现数据覆盖或重复处理。
- TRD-2026-H1-21风险：MKT子任务和费效字段来自外部项目管控接口，接口无数据时前端不得凭mktId伪造费效。
- TRD-2026-H1-10风险：查询优化仅涉及查询功能增量，PRD不得写成资金写入链路或新的幂等改造。
- TRD-2025-Q1-24风险：只完成工单受理不等于已完成敏感API鉴权，需保留权限系统接入验收项。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/common-risks.md#TRD-批次4-newadmin.jpos` |
