---
schema_version: 1
id: SEP-RULE-098
type: business-rule
title: jposMiddleware · data-model · TRD…
domain: sep
tags:
- data-model
- TRD-批次4-jposMiddleware
- sep
- jposMiddleware:data-model#TRD-批次4-jposMiddleware
summary: '[TRD-批次4-jposMiddleware] - TRD-2025-Q3-余额汇总数据事实：queryUserBeanSummary入参至少包含pin，文档未给出完整出参时不能补造余额字段。 - TRD-2025-其他-PC前后端分离数据事实：门面查询会补site=301、callerId、businessId、…'
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/data-model.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware:data-model#TRD-批次4-jposMiddleware
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/data-model.md
  legacy_line: 16
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: jposMiddleware
  rule_type: section
  trigger: TRD-批次4-jposMiddleware
  conclusion: '[TRD-批次4-jposMiddleware] - TRD-2025-Q3-余额汇总数据事实：queryUserBeanSummary入参至少包含pin，文档未给出完整出参时不能补造余额字段。 - TRD-2025-其他-PC前后端分离数据事实：门面查询会补site=301、callerId、businessId、…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · data-model · TRD…

## 定义
[TRD-批次4-jposMiddleware] - TRD-2025-Q3-余额汇总数据事实：queryUserBeanSummary入参至少包含pin，文档未给出完整出参时不能补造余额字段。 - TRD-2025-其他-PC前后端分离数据事实：门面查询会补site=301、callerId、businessId、…

## 结构
#### [TRD-批次4-jposMiddleware]

- TRD-2025-Q3-余额汇总数据事实：queryUserBeanSummary入参至少包含pin，文档未给出完整出参时不能补造余额字段。
- TRD-2025-其他-PC前后端分离数据事实：门面查询会补site=301、callerId、businessId、key、domain和signature等调用字段。
- TRD-2025-Q2-32数据事实：NoCount流水查询的核心差异是返回明细不返回总条数，分页模型不得依赖total。
- TRD-2025-Q3-12数据事实：隐藏流水是展示侧过滤口径，不能删除或篡改底层交易流水记录。
- TRD-2026-H1-6数据事实：登录态治理涉及skey老接口、token老接口和verifyWQAuthTokn三类旧接入方式。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/data-model.md#TRD-批次4-jposMiddleware` |
