---
schema_version: 1
id: FINANCE-INT-014
type: integration
title: jifen-soa · capabilities · C1. 京豆…
domain: finance
tags:
- capabilities
- C1. 京豆发扣退查门面
- finance
- jifen-soa:capabilities#C1. 京豆发扣退查门面
summary: C1. 京豆发扣退查门面 - 业务说明：为业务方提供京豆发放、扣减、强扣、回滚、余额与过期查询能力。 - upstream： - 外部 JSF/RPC 调用方（具体系统需在消费方仓反查） - JPOS 任务/运营链路 - downstream：
  - jingbean-core 账本/余额能力 - marketingb…
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/capabilities.md#C1. 京豆发扣退查门面
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:capabilities#C1. 京豆发扣退查门面
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · capabilities · C1. 京豆…

## 定义
C1. 京豆发扣退查门面 - 业务说明：为业务方提供京豆发放、扣减、强扣、回滚、余额与过期查询能力。 - upstream： - 外部 JSF/RPC 调用方（具体系统需在消费方仓反查） - JPOS 任务/运营链路 - downstream： - jingbean-core 账本/余额能力 - marketingb…

## 结构
##### C1. 京豆发扣退查门面

- 业务说明：为业务方提供京豆发放、扣减、强扣、回滚、余额与过期查询能力。
- upstream：
- 外部 JSF/RPC 调用方（具体系统需在消费方仓反查）
- JPOS 任务/运营链路
- downstream：
- jingbean-core 账本/余额能力
- marketingbeans 营销豆处理
- points-expire 过期查询
- bean-deduction-rule 抵扣规则

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/capabilities.md#C1. 京豆发扣退查门面` |
