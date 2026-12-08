---
schema_version: 1
id: SEP-RULE-028
type: business-rule
title: 活动商品表读写promo cost detail、jingbean…
domain: sep
tags:
- 活动商品表读写promo_cost_detail、jingbean_cost_detail和开关字段
- 提报与缓存同步不能漏字段
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 活动商品表读写 promo cost detail 、 jingbean cost detail 和开关字段，提报与缓存同步不能漏字段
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
  legacy_id: jd-sep-R013
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 26
  legacy_end_line: 26
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareMapper
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: 活动商品表读写 promo cost detail 、 jingbean cost detail 和开关字段，提报与缓存同步不能漏字段
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动商品表读写promo cost detail、jingbean…

## 定义
活动商品表读写 promo cost detail 、 jingbean cost detail 和开关字段，提报与缓存同步不能漏字段

## 结构
- [jd-sep-R013] `ActivityWareMapper`:活动商品表读写`promo_cost_detail`、`jingbean_cost_detail`和开关字段，提报与缓存同步不能漏字段(来源:TRD-2025-Q3-7-积分商城重构系分,代码已验证ActivityWareMapper,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
