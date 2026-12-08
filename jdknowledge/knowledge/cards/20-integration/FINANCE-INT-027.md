---
schema_version: 1
id: FINANCE-INT-027
type: integration
title: jifen-soa · responsibilities · TR…
domain: finance
tags:
- responsibilities
- TRD-批次3-jifen-soa
- finance
- jifen-soa:responsibilities#TRD-批次3-jifen-soa
summary: '[TRD-批次3-jifen-soa] - TRD-2025-Q1-18-B商场闭店扣豆明确本仓承接B商场扣豆入参校验和强扣请求转发，不负责营销豆过期流水展示。 - TRD-2025-Q2-14-B商场退款扣豆明确本仓需要关注退款扣豆接口的锁释放和限流，不把锁优化写成业务金额规则。
  - TRD-2025-Q1-18-…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/responsibilities.md#TRD-批次3-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:responsibilities#TRD-批次3-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/responsibilities.md
  legacy_line: 22
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · responsibilities · TR…

## 定义
[TRD-批次3-jifen-soa] - TRD-2025-Q1-18-B商场闭店扣豆明确本仓承接B商场扣豆入参校验和强扣请求转发，不负责营销豆过期流水展示。 - TRD-2025-Q2-14-B商场退款扣豆明确本仓需要关注退款扣豆接口的锁释放和限流，不把锁优化写成业务金额规则。 - TRD-2025-Q1-18-…

## 结构
#### [TRD-批次3-jifen-soa]

- TRD-2025-Q1-18-B商场闭店扣豆明确本仓承接B商场扣豆入参校验和强扣请求转发，不负责营销豆过期流水展示。
- TRD-2025-Q2-14-B商场退款扣豆明确本仓需要关注退款扣豆接口的锁释放和限流，不把锁优化写成业务金额规则。
- TRD-2025-Q1-18-B商场闭店扣豆要求PRD写清`callerId`、`businessId`、`pin`、`accountNo`、`pointsNum`和租户信息，便于账本追溯。
- TRD-2025-Q2-14-B商场退款扣豆要求接口异常时保留业务异常日志关键字，便于灰度期间发现退款扣豆失败。
- TRD-2025-Q2-14-B商场退款扣豆需求说明未采用原“豌豆计算流程修改”方案，知识库只沉淀已落地的锁优化口径。
- TRD-2025-Q1-18-B商场闭店扣豆和TRD-2025-Q2-14-B商场退款扣豆均不改变抵扣规则计算，相关规则应转到bean-deduction-rule。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/responsibilities.md#TRD-批次3-jifen-soa` |
