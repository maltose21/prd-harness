---
schema_version: 1
id: MALL-INT-026
type: integration
title: point-shop-sep · capabilities · C…
domain: mall
tags:
- capabilities
- C1. 通兑积分兑换与回滚
- mall
- point-shop-sep:capabilities#C1. 通兑积分兑换与回滚
summary: C1. 通兑积分兑换与回滚 - 业务说明：面向外部接入方提供积分兑换、兑换记录查询和积分回滚。 - upstream： - 兑鸥/外部接入方 - jd-sep/商城调用方 - downstream： - point-shop-sep-score
  积分账户与风控 - 外部积分供应商 - jifen-soa 京豆适配
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/capabilities.md#C1. 通兑积分兑换与回滚
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep:capabilities#C1. 通兑积分兑换与回滚
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep
  upstream: point-shop-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · capabilities · C…

## 定义
C1. 通兑积分兑换与回滚 - 业务说明：面向外部接入方提供积分兑换、兑换记录查询和积分回滚。 - upstream： - 兑鸥/外部接入方 - jd-sep/商城调用方 - downstream： - point-shop-sep-score 积分账户与风控 - 外部积分供应商 - jifen-soa 京豆适配

## 结构
##### C1. 通兑积分兑换与回滚

- 业务说明：面向外部接入方提供积分兑换、兑换记录查询和积分回滚。
- upstream：
- 兑鸥/外部接入方
- jd-sep/商城调用方
- downstream：
- point-shop-sep-score 积分账户与风控
- 外部积分供应商
- jifen-soa 京豆适配

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/capabilities.md#C1. 通兑积分兑换与回滚` |
