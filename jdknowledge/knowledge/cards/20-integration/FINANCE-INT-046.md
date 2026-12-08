---
schema_version: 1
id: FINANCE-INT-046
type: integration
title: jingbean-core · capabilities · TR…（2）
domain: finance
tags:
- capabilities
- TRD-批次5-jingbean-core
- finance
- jingbean-core:capabilities#TRD-批次5-jingbean-core
summary: '[TRD-批次5-jingbean-core] - TRD-2025-Q1-10 jingbean-core承担积分兑京豆的核心交易、失败日志查询和发/扣豆动作编排能力。 - TRD-2025-Q2-35死锁修复要求核心链路优先使用唯一键或id定位更新，避免非唯一索引导致间隙锁。
  - TRD-2026-H1-12退款…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/capabilities.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:capabilities#TRD-批次5-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/capabilities.md
  legacy_line: 43
  legacy_end_line: 47
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-core
  upstream: jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · capabilities · TR…（2）

## 定义
[TRD-批次5-jingbean-core] - TRD-2025-Q1-10 jingbean-core承担积分兑京豆的核心交易、失败日志查询和发/扣豆动作编排能力。 - TRD-2025-Q2-35死锁修复要求核心链路优先使用唯一键或id定位更新，避免非唯一索引导致间隙锁。 - TRD-2026-H1-12退款…

## 结构
#### [TRD-批次5-jingbean-core]

- TRD-2025-Q1-10 jingbean-core承担积分兑京豆的核心交易、失败日志查询和发/扣豆动作编排能力。
- TRD-2025-Q2-35死锁修复要求核心链路优先使用唯一键或id定位更新，避免非唯一索引导致间隙锁。
- TRD-2026-H1-12退款到账延迟要求取消订单流程中积分回滚、资格回滚、库存回滚均具备幂等语义。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/capabilities.md#TRD-批次5-jingbean-core` |
