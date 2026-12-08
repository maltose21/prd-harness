---
schema_version: 1
id: JOBS-INT-004
type: integration
title: jbeanAccount · capabilities · TRD…
domain: jobs
tags:
- capabilities
- TRD-批次5-jbeanAccount
- jobs
- jbeanAccount:capabilities#TRD-批次5-jbeanAccount
summary: '[TRD-批次5-jbeanAccount] - TRD-2025-Q1-02过期扣除要求jbeanAccount保留按pin查询、手工扣除、失败重试和回滚扣除的运维能力。 - TRD-2025-Q2-13数据统计支持domain要求账务统计可把费用归因到业务域，便于营销费用范围确认。
  - TRD-其他-KSA要求账…'
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/capabilities.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jbeanAccount:capabilities#TRD-批次5-jbeanAccount
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/capabilities.md
  legacy_line: 24
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jbeanAccount
  upstream: jbeanAccount
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · capabilities · TRD…

## 定义
[TRD-批次5-jbeanAccount] - TRD-2025-Q1-02过期扣除要求jbeanAccount保留按pin查询、手工扣除、失败重试和回滚扣除的运维能力。 - TRD-2025-Q2-13数据统计支持domain要求账务统计可把费用归因到业务域，便于营销费用范围确认。 - TRD-其他-KSA要求账…

## 结构
#### [TRD-批次5-jbeanAccount]

- TRD-2025-Q1-02过期扣除要求jbeanAccount保留按pin查询、手工扣除、失败重试和回滚扣除的运维能力。
- TRD-2025-Q2-13数据统计支持domain要求账务统计可把费用归因到业务域，便于营销费用范围确认。
- TRD-其他-KSA要求账务侧识别`TransactionDetailTransform`交易流水和`points_expire`过期消息两类跨境数据输入。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/capabilities.md#TRD-批次5-jbeanAccount` |
