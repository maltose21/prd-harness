---
schema_version: 1
id: FINANCE-INT-002
type: integration
title: bean-deduction-rule · capabilitie…（2）
domain: finance
tags:
- capabilities
- C1. 京豆抵扣规则试算与分摊
- finance
- bean-deduction-rule:capabilities#C1. 京豆抵扣规则试算与分摊
summary: C1. 京豆抵扣规则试算与分摊 - 业务说明：按站点、渠道、用户、SKU 和费用项计算可用豆、到手价和分摊结果。 - upstream： - 订单试算/结算调用方 - jingbean-core 抵扣门面 - downstream：
  - OCS 商品校验 - 规则配置库 - 用户/公司豆余额
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/capabilities.md#C1. 京豆抵扣规则试算与分摊
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:capabilities#C1. 京豆抵扣规则试算与分摊
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  upstream: bean-deduction-rule
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · capabilitie…（2）

## 定义
C1. 京豆抵扣规则试算与分摊 - 业务说明：按站点、渠道、用户、SKU 和费用项计算可用豆、到手价和分摊结果。 - upstream： - 订单试算/结算调用方 - jingbean-core 抵扣门面 - downstream： - OCS 商品校验 - 规则配置库 - 用户/公司豆余额

## 结构
##### C1. 京豆抵扣规则试算与分摊

- 业务说明：按站点、渠道、用户、SKU 和费用项计算可用豆、到手价和分摊结果。
- upstream：
- 订单试算/结算调用方
- jingbean-core 抵扣门面
- downstream：
- OCS 商品校验
- 规则配置库
- 用户/公司豆余额

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/capabilities.md#C1. 京豆抵扣规则试算与分摊` |
