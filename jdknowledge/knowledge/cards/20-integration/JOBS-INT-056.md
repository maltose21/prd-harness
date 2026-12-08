---
schema_version: 1
id: JOBS-INT-056
type: integration
title: points-expire · capabilities · TR…
domain: jobs
tags:
- capabilities
- TRD-批次5-points-expire
- jobs
- points-expire:capabilities#TRD-批次5-points-expire
summary: '[TRD-批次5-points-expire] - TRD-2025-Q1-02酒行过期要求支持按租户、站点、积分类型和年份批量圈定过期用户并进入扣减链路。 - TRD-2025-Q2-7 PLUS过期通知要求支持未来30天过期营销豆人群识别，优先通过大数据出数而不是登录实时全量查询。
  - TRD-2026-H1-1…'
confidence: tentative
source_refs:
- applications/points-expire/system_facts/capabilities.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:capabilities#TRD-批次5-points-expire
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/capabilities.md
  legacy_line: 35
  legacy_end_line: 39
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

# points-expire · capabilities · TR…

## 定义
[TRD-批次5-points-expire] - TRD-2025-Q1-02酒行过期要求支持按租户、站点、积分类型和年份批量圈定过期用户并进入扣减链路。 - TRD-2025-Q2-7 PLUS过期通知要求支持未来30天过期营销豆人群识别，优先通过大数据出数而不是登录实时全量查询。 - TRD-2026-H1-1…

## 结构
#### [TRD-批次5-points-expire]

- TRD-2025-Q1-02酒行过期要求支持按租户、站点、积分类型和年份批量圈定过期用户并进入扣减链路。
- TRD-2025-Q2-7 PLUS过期通知要求支持未来30天过期营销豆人群识别，优先通过大数据出数而不是登录实时全量查询。
- TRD-2026-H1-16过期推送优化要求按京豆标签、过期数量和推送策略选择APP、短信或AI外呼，并兼容旧推送任务。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/capabilities.md#TRD-批次5-points-expire` |
