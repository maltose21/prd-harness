---
schema_version: 1
id: SEP-INT-022
type: integration
title: jd-sep · responsibilities · 做什么
domain: sep
tags:
- responsibilities
- 做什么
- sep
- jd-sep:responsibilities#做什么
summary: 做什么 - 提供积分商城老架构兑换订单查询、取消、活动商品、兑换限制、商家侧服务和积分操作。 - 按开关规则在老链路与新 fin-point-mall 链路间分流。 - 承接商家后台、C 端/外部查询、订单物流更新和积分消费回滚。
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · responsibilities · 做什么

## 定义
做什么 - 提供积分商城老架构兑换订单查询、取消、活动商品、兑换限制、商家侧服务和积分操作。 - 按开关规则在老链路与新 fin-point-mall 链路间分流。 - 承接商家后台、C 端/外部查询、订单物流更新和积分消费回滚。

## 结构
#### 做什么

- 提供积分商城老架构兑换订单查询、取消、活动商品、兑换限制、商家侧服务和积分操作。
- 按开关规则在老链路与新 fin-point-mall 链路间分流。
- 承接商家后台、C 端/外部查询、订单物流更新和积分消费回滚。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/responsibilities.md#做什么` |
