---
schema_version: 1
id: FINANCE-INT-043
type: integration
title: jingbean-core · capabilities · C2…
domain: finance
tags:
- capabilities
- C2. 京豆抵扣规则计算
- finance
- jingbean-core:capabilities#C2. 京豆抵扣规则计算
summary: C2. 京豆抵扣规则计算 - 业务说明：按站点、渠道、用户规则计算可用豆并拆分到 SKU/费用维度。 - upstream： - 订单抵扣试算与结算调用方 - downstream： - bean-deduction-rule
  规则配置 - 活动规则缓存
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/capabilities.md#C2. 京豆抵扣规则计算
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:capabilities#C2. 京豆抵扣规则计算
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/capabilities.md
  legacy_line: 18
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-core
  upstream: jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · capabilities · C2…

## 定义
C2. 京豆抵扣规则计算 - 业务说明：按站点、渠道、用户规则计算可用豆并拆分到 SKU/费用维度。 - upstream： - 订单抵扣试算与结算调用方 - downstream： - bean-deduction-rule 规则配置 - 活动规则缓存

## 结构
##### C2. 京豆抵扣规则计算

- 业务说明：按站点、渠道、用户规则计算可用豆并拆分到 SKU/费用维度。
- upstream：
- 订单抵扣试算与结算调用方
- downstream：
- bean-deduction-rule 规则配置
- 活动规则缓存

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/capabilities.md#C2. 京豆抵扣规则计算` |
