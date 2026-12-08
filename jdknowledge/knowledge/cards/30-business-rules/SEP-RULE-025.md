---
schema_version: 1
id: SEP-RULE-025
type: business-rule
title: 租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验
domain: sep
tags:
- 租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R010
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: BusinessMapper
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: 租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验

## 定义
租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验

## 结构
- [jd-sep-R010] `BusinessMapper`:租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验(来源:TRD-2026-H1-1-京豆商城设计,代码已验证BusinessMapper,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
