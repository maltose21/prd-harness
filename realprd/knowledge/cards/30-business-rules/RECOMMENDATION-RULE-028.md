---
schema_version: 1
id: RECOMMENDATION-RULE-028
type: business-rule
title: scope boundary · 本域不管什么（5）
domain: recommendation
tags:
- 本域不管什么
- recommendation
- scope_boundary:本域不管什么
summary: 本域不管什么 - 即买即用中台如何做最终权益比价；推荐域只提供卡相关候选和结果。 - 外部算法内部如何预测价格；推荐域只定义输入含义、返回结果和异常处理。 - 页面样式、曝光策略和端侧点击交互；只描述应提供的业务信息。 - 礼品卡、红包、激励、营销标签等系统的内部执行机制；只写依赖和业务影响。
  - 订单取消后的退款主…
confidence: tentative
source_refs:
- knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md#本域不管什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: scope_boundary:本域不管什么
  legacy_type: section
  legacy_path: product-prd-framework/03_domain_packs/recommendation/scope_boundary.md
  legacy_line: 12
  legacy_end_line: 19
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 本域不管什么
  conclusion: 本域不管什么 - 即买即用中台如何做最终权益比价；推荐域只提供卡相关候选和结果。 - 外部算法内部如何预测价格；推荐域只定义输入含义、返回结果和异常处理。 - 页面样式、曝光策略和端侧点击交互；只描述应提供的业务信息。
    - 礼品卡、红包、激励、营销标签等系统的内部执行机制；只写依赖和业务影响。 - 订单取消后的退款主…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# scope boundary · 本域不管什么（5）

## 定义
本域不管什么 - 即买即用中台如何做最终权益比价；推荐域只提供卡相关候选和结果。 - 外部算法内部如何预测价格；推荐域只定义输入含义、返回结果和异常处理。 - 页面样式、曝光策略和端侧点击交互；只描述应提供的业务信息。 - 礼品卡、红包、激励、营销标签等系统的内部执行机制；只写依赖和业务影响。 - 订单取消后的退款主…

## 结构
#### 本域不管什么

- 即买即用中台如何做最终权益比价；推荐域只提供卡相关候选和结果。
- 外部算法内部如何预测价格；推荐域只定义输入含义、返回结果和异常处理。
- 页面样式、曝光策略和端侧点击交互；只描述应提供的业务信息。
- 礼品卡、红包、激励、营销标签等系统的内部执行机制；只写依赖和业务影响。
- 订单取消后的退款主链路；如需同步推荐或充值记录，按跨模块边界另列待确认。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md#本域不管什么` |
