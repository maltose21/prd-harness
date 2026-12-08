---
schema_version: 1
id: FINANCE-INT-018
type: integration
title: jifen-soa · capabilities · TRD-批次…（2）
domain: finance
tags:
- capabilities
- TRD-批次5-jifen-soa
- finance
- jifen-soa:capabilities#TRD-批次5-jifen-soa
summary: '[TRD-批次5-jifen-soa] - TRD-2025-Q1-10洗豆中台能力包括兑换发起、兑换状态查询、兑换明细分页和兑换积分/京豆汇总查询四类接口。 - TRD-2025-Q1-10应急预案要求jifen-soa能支撑失败兑换定位，后续由核心/台账执行状态修正或资金回滚。
  - TRD-2026-H2-4预警…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/capabilities.md#TRD-批次5-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:capabilities#TRD-批次5-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/capabilities.md
  legacy_line: 45
  legacy_end_line: 49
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

# jifen-soa · capabilities · TRD-批次…（2）

## 定义
[TRD-批次5-jifen-soa] - TRD-2025-Q1-10洗豆中台能力包括兑换发起、兑换状态查询、兑换明细分页和兑换积分/京豆汇总查询四类接口。 - TRD-2025-Q1-10应急预案要求jifen-soa能支撑失败兑换定位，后续由核心/台账执行状态修正或资金回滚。 - TRD-2026-H2-4预警…

## 结构
#### [TRD-批次5-jifen-soa]

- TRD-2025-Q1-10洗豆中台能力包括兑换发起、兑换状态查询、兑换明细分页和兑换积分/京豆汇总查询四类接口。
- TRD-2025-Q1-10应急预案要求jifen-soa能支撑失败兑换定位，后续由核心/台账执行状态修正或资金回滚。
- TRD-2026-H2-4预警agent要求京豆对外服务补充活动信息查询能力，输出活动、豆池、关注人和日消耗统计给工作流卡片。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/capabilities.md#TRD-批次5-jifen-soa` |
