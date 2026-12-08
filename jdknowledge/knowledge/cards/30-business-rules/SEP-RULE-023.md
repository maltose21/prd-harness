---
schema_version: 1
id: SEP-RULE-023
type: business-rule
title: 活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传
domain: sep
tags:
- 活动商品成本分摊信息需同步到缓存
- 供新架构下单读取和透传
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传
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
  legacy_id: jd-sep-R008
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareBathAddServiceImpl.bathAddActivityWare
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: 活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传

## 定义
活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传

## 结构
- [jd-sep-R008] `ActivityWareBathAddServiceImpl.bathAddActivityWare`:活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传(来源:TRD-2026-H1-1-PRD和任务分工,代码已验证ActivityWareBathAddServiceImpl.bathAddActivityWare,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
