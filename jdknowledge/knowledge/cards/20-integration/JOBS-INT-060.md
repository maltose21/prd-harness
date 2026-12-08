---
schema_version: 1
id: JOBS-INT-060
type: integration
title: points-expire · responsibilities…
domain: jobs
tags:
- responsibilities
- 做什么
- jobs
- points-expire:responsibilities#做什么
summary: 做什么 - 计算并扣除用户过期普通豆，支持失败重试、余额对比、过期查询、短信/通知。 - 维护用户年度余额、过期扣减任务和过期消息记录。 - 向上游提供普通豆年底/区间过期数查询。
confidence: tentative
source_refs:
- applications/points-expire/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: points-expire
  upstream: points-expire
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# points-expire · responsibilities…

## 定义
做什么 - 计算并扣除用户过期普通豆，支持失败重试、余额对比、过期查询、短信/通知。 - 维护用户年度余额、过期扣减任务和过期消息记录。 - 向上游提供普通豆年底/区间过期数查询。

## 结构
#### 做什么

- 计算并扣除用户过期普通豆，支持失败重试、余额对比、过期查询、短信/通知。
- 维护用户年度余额、过期扣减任务和过期消息记录。
- 向上游提供普通豆年底/区间过期数查询。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/responsibilities.md#做什么` |
