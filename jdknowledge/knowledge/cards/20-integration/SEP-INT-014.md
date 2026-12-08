---
schema_version: 1
id: SEP-INT-014
type: integration
title: jd-sep · capabilities · TRD-批次5-j…
domain: sep
tags:
- capabilities
- TRD-批次5-jd-sep
- sep
- jd-sep:capabilities#TRD-批次5-jd-sep
summary: '[TRD-批次5-jd-sep] - TRD-2025-Q1-10洗豆链路要求jd-sep承接资产侧验资、扣积分、兑换异常补偿三段能力，输出给中台的不是单一“发豆”动作。 - TRD-2025-Q1-10挽单验资要求在兑换/挽单入口先确认用户积分余额和业务身份，验资失败不得继续发起京豆侧发放。
  - TRD-2026-…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/capabilities.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:capabilities#TRD-批次5-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/capabilities.md
  legacy_line: 44
  legacy_end_line: 49
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · capabilities · TRD-批次5-j…

## 定义
[TRD-批次5-jd-sep] - TRD-2025-Q1-10洗豆链路要求jd-sep承接资产侧验资、扣积分、兑换异常补偿三段能力，输出给中台的不是单一“发豆”动作。 - TRD-2025-Q1-10挽单验资要求在兑换/挽单入口先确认用户积分余额和业务身份，验资失败不得继续发起京豆侧发放。 - TRD-2026-…

## 结构
#### [TRD-批次5-jd-sep]

- TRD-2025-Q1-10洗豆链路要求jd-sep承接资产侧验资、扣积分、兑换异常补偿三段能力，输出给中台的不是单一“发豆”动作。
- TRD-2025-Q1-10挽单验资要求在兑换/挽单入口先确认用户积分余额和业务身份，验资失败不得继续发起京豆侧发放。
- TRD-2026-H2-14用户中心下线补充了按用户行为写入`se_customer`的幂等保护能力，MQ、SOA、Task三入口需共享同一业务去重口径。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/capabilities.md#TRD-批次5-jd-sep` |
