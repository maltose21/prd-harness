---
schema_version: 1
id: SEP-RULE-029
type: business-rule
title: 老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配…
domain: sep
tags:
- 老后台批量添加活动商品入口仍存在
- PLUS大促动态新增库存/商品配置需求需走后台批量能力边界
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配置需求需走后台批量能力边界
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
  legacy_id: jd-sep-R014
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 27
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityController.doBatchAddActivityWare
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: 老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配置需求需走后台批量能力边界
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配…

## 定义
老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配置需求需走后台批量能力边界

## 结构
- [jd-sep-R014] `ActivityController.doBatchAddActivityWare`:老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配置需求需走后台批量能力边界(来源:TRD-2025-Q2-21-plus大促库存系分,代码已验证ActivityController.doBatchAddActivityWare,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
