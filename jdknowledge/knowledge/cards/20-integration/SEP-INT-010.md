---
schema_version: 1
id: SEP-INT-010
type: integration
title: jd-sep · capabilities · C1. 积分商城老…
domain: sep
tags:
- capabilities
- C1. 积分商城老架构兑换服务
- sep
- jd-sep:capabilities#C1. 积分商城老架构兑换服务
summary: C1. 积分商城老架构兑换服务 - 业务说明：提供兑换查询、提交分流、取消、活动商品和商家服务，是老链路入口。 - upstream： - C 端/商家端/外部查询调用方 - fin-point-mall 新链路协作 - downstream：
  - fin-point-mall - point-shop-sep-sc…
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/capabilities.md#C1. 积分商城老架构兑换服务
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:capabilities#C1. 积分商城老架构兑换服务
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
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

# jd-sep · capabilities · C1. 积分商城老…

## 定义
C1. 积分商城老架构兑换服务 - 业务说明：提供兑换查询、提交分流、取消、活动商品和商家服务，是老链路入口。 - upstream： - C 端/商家端/外部查询调用方 - fin-point-mall 新链路协作 - downstream： - fin-point-mall - point-shop-sep-sc…

## 结构
##### C1. 积分商城老架构兑换服务

- 业务说明：提供兑换查询、提交分流、取消、活动商品和商家服务，是老链路入口。
- upstream：
- C 端/商家端/外部查询调用方
- fin-point-mall 新链路协作
- downstream：
- fin-point-mall
- point-shop-sep-score
- 库存/物流/优惠券/积分服务

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/capabilities.md#C1. 积分商城老架构兑换服务` |
