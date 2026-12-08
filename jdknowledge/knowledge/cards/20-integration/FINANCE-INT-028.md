---
schema_version: 1
id: FINANCE-INT-028
type: integration
title: jifen-soa · responsibilities · TR…（2）
domain: finance
tags:
- responsibilities
- TRD-批次5-jifen-soa
- finance
- jifen-soa:responsibilities#TRD-批次5-jifen-soa
summary: '[TRD-批次5-jifen-soa] - TRD-2025-Q1-10洗豆链路中jifen-soa负责承接外部兑换请求并转译为京豆核心可识别的交易动作。 - TRD-2025-Q1-10洗豆应急中jifen-soa负责提供按pin/业务/时间窗口查询兑换明细的排障入口。
  - TRD-2025-Q2-7 plus过期…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/responsibilities.md#TRD-批次5-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:responsibilities#TRD-批次5-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/responsibilities.md
  legacy_line: 31
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · responsibilities · TR…（2）

## 定义
[TRD-批次5-jifen-soa] - TRD-2025-Q1-10洗豆链路中jifen-soa负责承接外部兑换请求并转译为京豆核心可识别的交易动作。 - TRD-2025-Q1-10洗豆应急中jifen-soa负责提供按pin/业务/时间窗口查询兑换明细的排障入口。 - TRD-2025-Q2-7 plus过期…

## 结构
#### [TRD-批次5-jifen-soa]

- TRD-2025-Q1-10洗豆链路中jifen-soa负责承接外部兑换请求并转译为京豆核心可识别的交易动作。
- TRD-2025-Q1-10洗豆应急中jifen-soa负责提供按pin/业务/时间窗口查询兑换明细的排障入口。
- TRD-2025-Q2-7 plus过期通知中jifen-soa负责提供普通豆/营销豆过期查询口径，供上游判断是否触达用户。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/responsibilities.md#TRD-批次5-jifen-soa` |
