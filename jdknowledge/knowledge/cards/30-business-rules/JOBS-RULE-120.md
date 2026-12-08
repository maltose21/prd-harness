---
schema_version: 1
id: JOBS-RULE-120
type: business-rule
title: points-expire · common-risks · TR…
domain: jobs
tags:
- common-risks
- TRD-批次5-points-expire
- jobs
- points-expire:common-risks#TRD-批次5-points-expire
summary: '[TRD-批次5-points-expire] - TRD-2025-Q1-02演练日志明确有“not real deduct”模式，验收时必须确认真实扣减开关状态，避免误以为已完成资损扣减。 - TRD-2025-Q2-7用户登录即查过期会产生大量无效查询，PLUS提醒应避免将3000w用户流量压到实时链路。
  -…'
confidence: tentative
source_refs:
- applications/points-expire/system_facts/common-risks.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire:common-risks#TRD-批次5-points-expire
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/common-risks.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: points-expire
  rule_type: section
  trigger: TRD-批次5-points-expire
  conclusion: '[TRD-批次5-points-expire] - TRD-2025-Q1-02演练日志明确有“not real deduct”模式，验收时必须确认真实扣减开关状态，避免误以为已完成资损扣减。 - TRD-2025-Q2-7用户登录即查过期会产生大量无效查询，PLUS提醒应避免将3000w用户流量压到实时链路。
    -…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# points-expire · common-risks · TR…

## 定义
[TRD-批次5-points-expire] - TRD-2025-Q1-02演练日志明确有“not real deduct”模式，验收时必须确认真实扣减开关状态，避免误以为已完成资损扣减。 - TRD-2025-Q2-7用户登录即查过期会产生大量无效查询，PLUS提醒应避免将3000w用户流量压到实时链路。 -…

## 结构
#### [TRD-批次5-points-expire]

- TRD-2025-Q1-02演练日志明确有“not real deduct”模式，验收时必须确认真实扣减开关状态，避免误以为已完成资损扣减。
- TRD-2025-Q2-7用户登录即查过期会产生大量无效查询，PLUS提醒应避免将3000w用户流量压到实时链路。
- TRD-2026-H1-16推送失败表需要单独复核失败原因，策略命中失败不能回退成无差别老推送。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/common-risks.md#TRD-批次5-points-expire` |
