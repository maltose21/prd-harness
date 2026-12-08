---
schema_version: 1
id: FINANCE-INT-062
type: integration
title: marketingbeans · capabilities · T…（3）
domain: finance
tags:
- capabilities
- TRD-批次5-marketingbeans
- finance
- marketingbeans:capabilities#TRD-批次5-marketingbeans
summary: '[TRD-批次5-marketingbeans] - TRD-2026-H1-16过期推送要求marketingbeans-work负责圈选过期pin，并按策略最大天数改造当前固定7天的统计范围。 - TRD-2025-Q4有效期处理要求营销豆台账区分可用余额、冻结/不可用余额和过期余额，过期或提现失败不能混淆账户状…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/capabilities.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:capabilities#TRD-批次5-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/capabilities.md
  legacy_line: 52
  legacy_end_line: 56
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · capabilities · T…（3）

## 定义
[TRD-批次5-marketingbeans] - TRD-2026-H1-16过期推送要求marketingbeans-work负责圈选过期pin，并按策略最大天数改造当前固定7天的统计范围。 - TRD-2025-Q4有效期处理要求营销豆台账区分可用余额、冻结/不可用余额和过期余额，过期或提现失败不能混淆账户状…

## 结构
#### [TRD-批次5-marketingbeans]

- TRD-2026-H1-16过期推送要求marketingbeans-work负责圈选过期pin，并按策略最大天数改造当前固定7天的统计范围。
- TRD-2025-Q4有效期处理要求营销豆台账区分可用余额、冻结/不可用余额和过期余额，过期或提现失败不能混淆账户状态。
- TRD-2025-Q1-26/T-Q2-35死锁材料要求营销豆台账具备并发回滚拦截、幂等判重和统计唯一键更新能力。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/capabilities.md#TRD-批次5-marketingbeans` |
