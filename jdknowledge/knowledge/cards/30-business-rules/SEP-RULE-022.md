---
schema_version: 1
id: SEP-RULE-022
type: business-rule
title: 京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，…
domain: sep
tags:
- 京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性
- 校验通过后落库
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库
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
  legacy_id: jd-sep-R007
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareBathAddService.bathAddActivityWare
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: 京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，…

## 定义
京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库

## 结构
- [jd-sep-R007] `ActivityWareBathAddService.bathAddActivityWare`:京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库(来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareBathAddService.bathAddActivityWare,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
