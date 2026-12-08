---
schema_version: 1
id: JOBS-RULE-123
type: business-rule
title: points-expire · data-model · TRD-…
domain: jobs
tags:
- data-model
- TRD-批次5-points-expire
- jobs
- points-expire:data-model#TRD-批次5-points-expire
summary: '[TRD-批次5-points-expire] - TRD-2025-Q1-02过期扣减请求字段包含accountNo、amount、pin、pointsType、site、tenantId、year。 - TRD-2026-H1-16过期推送策略至少包含高活/低活标签、过期数量阈值、渠道类型、提前天数和落地页配置。…'
confidence: tentative
source_refs:
- applications/points-expire/system_facts/data-model.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire:data-model#TRD-批次5-points-expire
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/data-model.md
  legacy_line: 18
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: points-expire
  rule_type: section
  trigger: TRD-批次5-points-expire
  conclusion: '[TRD-批次5-points-expire] - TRD-2025-Q1-02过期扣减请求字段包含accountNo、amount、pin、pointsType、site、tenantId、year。 - TRD-2026-H1-16过期推送策略至少包含高活/低活标签、过期数量阈值、渠道类型、提前天数和落地页配置。…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# points-expire · data-model · TRD-…

## 定义
[TRD-批次5-points-expire] - TRD-2025-Q1-02过期扣减请求字段包含accountNo、amount、pin、pointsType、site、tenantId、year。 - TRD-2026-H1-16过期推送策略至少包含高活/低活标签、过期数量阈值、渠道类型、提前天数和落地页配置。…

## 结构
#### [TRD-批次5-points-expire]

- TRD-2025-Q1-02过期扣减请求字段包含accountNo、amount、pin、pointsType、site、tenantId、year。
- TRD-2026-H1-16过期推送策略至少包含高活/低活标签、过期数量阈值、渠道类型、提前天数和落地页配置。
- TRD-其他-首航过期提醒配置包含mqTopic、textPlanId.big、textPlanId.small、landPageUrl、invalidDay、sImgPath和mqTimeOut。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/data-model.md#TRD-批次5-points-expire` |
