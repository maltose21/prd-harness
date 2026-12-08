---
schema_version: 1
id: JOBS-INT-063
type: integration
title: points-expire · responsibilities…（4）
domain: jobs
tags:
- responsibilities
- TRD-批次5-points-expire
- jobs
- points-expire:responsibilities#TRD-批次5-points-expire
summary: '[TRD-批次5-points-expire] - TRD-2025-Q1-02 points-expire负责过期扣减执行和年度余额状态更新，台账消费结果由下游账本响应确认。 - TRD-2026-H1-16 points-expire/points-admin-job负责按策略生成待触达用户、调用经海路标签接口并…'
confidence: tentative
source_refs:
- applications/points-expire/system_facts/responsibilities.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:responsibilities#TRD-批次5-points-expire
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: points-expire
  upstream: points-expire
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# points-expire · responsibilities…（4）

## 定义
[TRD-批次5-points-expire] - TRD-2025-Q1-02 points-expire负责过期扣减执行和年度余额状态更新，台账消费结果由下游账本响应确认。 - TRD-2026-H1-16 points-expire/points-admin-job负责按策略生成待触达用户、调用经海路标签接口并…

## 结构
#### [TRD-批次5-points-expire]

- TRD-2025-Q1-02 points-expire负责过期扣减执行和年度余额状态更新，台账消费结果由下游账本响应确认。
- TRD-2026-H1-16 points-expire/points-admin-job负责按策略生成待触达用户、调用经海路标签接口并发起触达。
- TRD-2025-Q2-7 PLUS过期通知中points-expire不应承担低效登录实时查全量职责，优先消费离线/订阅结果。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/responsibilities.md#TRD-批次5-points-expire` |
