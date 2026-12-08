---
schema_version: 1
id: FINANCE-RULE-128
type: business-rule
title: jingbean-core · data-model · TRD-…（2）
domain: finance
tags:
- data-model
- TRD-批次5-jingbean-core
- finance
- jingbean-core:data-model#TRD-批次5-jingbean-core
summary: '[TRD-批次5-jingbean-core] - TRD-2025-Q1-10兑换失败日志需要保存pin、交易流水、状态、失败原因和时间窗口，以支持应急查询。 - TRD-2025-Q2-35用户收支统计表中的 unique
  key 语义为pin accountNo date statType pointsType…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/data-model.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:data-model#TRD-批次5-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/data-model.md
  legacy_line: 26
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-core
  rule_type: section
  trigger: TRD-批次5-jingbean-core
  conclusion: '[TRD-批次5-jingbean-core] - TRD-2025-Q1-10兑换失败日志需要保存pin、交易流水、状态、失败原因和时间窗口，以支持应急查询。 - TRD-2025-Q2-35用户收支统计表中的
    unique key 语义为pin accountNo date statType pointsType…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · data-model · TRD-…（2）

## 定义
[TRD-批次5-jingbean-core] - TRD-2025-Q1-10兑换失败日志需要保存pin、交易流水、状态、失败原因和时间窗口，以支持应急查询。 - TRD-2025-Q2-35用户收支统计表中的 unique key 语义为pin accountNo date statType pointsType…

## 结构
#### [TRD-批次5-jingbean-core]

- TRD-2025-Q1-10兑换失败日志需要保存pin、交易流水、状态、失败原因和时间窗口，以支持应急查询。
- TRD-2025-Q2-35用户收支统计表中的`unique_key`语义为pin_accountNo_date_statType_pointsType_buId_tenantId，更新需用唯一键或id定位。
- TRD-2026-H1-12取消/退款链路状态至少包含取消中、已取消、退积分、退资格、退库存和外部权益作废结果。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/data-model.md#TRD-批次5-jingbean-core` |
