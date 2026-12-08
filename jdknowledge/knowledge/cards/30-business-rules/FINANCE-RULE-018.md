---
schema_version: 1
id: FINANCE-RULE-018
type: business-rule
title: TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算…
domain: finance
tags:
- TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算
- 根据规则表达式识别组套并执行
- 消费
- 扣减
- 使用京豆
- 扣豆
- 强制消费
- 扣负
summary: TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算，根据规则表达式识别组套并执行屏蔽逻辑；真自营、包销3.0与指数商品的抵扣屏蔽逻辑应走统一配置化规则
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次6-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule-R014
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: '[无代码锚点,业务规则]'
  source: TRD-批次6
  repo: bean-deduction-rule
  rule_type: rule
  trigger: TRD-批次6-bean-deduction-rule
  conclusion: TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算，根据规则表达式识别组套并执行屏蔽逻辑；真自营、包销3.0与指数商品的抵扣屏蔽逻辑应走统一配置化规则
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算…

## 定义
TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算，根据规则表达式识别组套并执行屏蔽逻辑；真自营、包销3.0与指数商品的抵扣屏蔽逻辑应走统一配置化规则

## 结构
- [bean-deduction-rule-R014] TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算，根据规则表达式识别组套并执行屏蔽逻辑；真自营、包销3.0与指数商品的抵扣屏蔽逻辑应走统一配置化规则(来源:TRD-2025-Q3-22-包销3.0新架构,业务描述未代码确认,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次6-bean-deduction-rule` |
