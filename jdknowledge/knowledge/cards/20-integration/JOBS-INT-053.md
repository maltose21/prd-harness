---
schema_version: 1
id: JOBS-INT-053
type: integration
title: points-expire · capabilities · C1…
domain: jobs
tags:
- capabilities
- C1. 普通豆过期扣减任务
- jobs
- points-expire:capabilities#C1. 普通豆过期扣减任务
summary: C1. 普通豆过期扣减任务 - 业务说明：批量计算用户过期普通豆、调用余额/消费能力扣减，并维护年度过期记录。 - upstream： - 年度过期调度 - 过期查询调用方 - downstream： - jingbean-core
  余额/消费 - 短信/通知 - 用户年度余额表
confidence: tentative
source_refs:
- applications/points-expire/system_facts/capabilities.md#C1. 普通豆过期扣减任务
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:capabilities#C1. 普通豆过期扣减任务
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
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

# points-expire · capabilities · C1…

## 定义
C1. 普通豆过期扣减任务 - 业务说明：批量计算用户过期普通豆、调用余额/消费能力扣减，并维护年度过期记录。 - upstream： - 年度过期调度 - 过期查询调用方 - downstream： - jingbean-core 余额/消费 - 短信/通知 - 用户年度余额表

## 结构
##### C1. 普通豆过期扣减任务

- 业务说明：批量计算用户过期普通豆、调用余额/消费能力扣减，并维护年度过期记录。
- upstream：
- 年度过期调度
- 过期查询调用方
- downstream：
- jingbean-core 余额/消费
- 短信/通知
- 用户年度余额表

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/capabilities.md#C1. 普通豆过期扣减任务` |
