---
schema_version: 1
id: SEP-RULE-036
type: business-rule
title: 资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与…
domain: sep
tags:
- 资产侧兑换执行积分消费时必须保留业务入参和用户维度
- 不能把扣积分与发京豆写成一个不可拆的动作
- plus
- PLUS会员
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与发京豆写成一个不可拆的动作
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R020
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore
  source: TRD-批次5
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次5-jd-sep
  conclusion: 资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与发京豆写成一个不可拆的动作
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与…

## 定义
资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与发京豆写成一个不可拆的动作

## 结构
- [jd-sep-R020] `ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore`:资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与发京豆写成一个不可拆的动作(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep` |
