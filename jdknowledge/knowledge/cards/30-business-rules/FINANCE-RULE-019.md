---
schema_version: 1
id: FINANCE-RULE-019
type: business-rule
title: TRD-2025-Q3-22包销3.0数据示例使用bean ded…
domain: finance
tags:
- TRD-2025-Q3-22包销3.0数据示例使用bean_deduction_rule_exp
- 消费
- 扣减
- 抵扣
- 使用京豆
- 扣豆
- 强制消费
- 扣负
summary: TRD-2025-Q3-22包销3.0数据示例使用 bean deduction rule expression 保存 rule name=包销3.0 、 rule expression=tcsp==1&&bxsp==1 、优先级和结果JSON；新增组套类型需给出表达式、优先级和启停状态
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
  legacy_id: bean-deduction-rule-R015
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: '[无代码锚点,业务规则]'
  source: TRD-批次6
  repo: bean-deduction-rule
  rule_type: rule
  trigger: TRD-批次6-bean-deduction-rule
  conclusion: TRD-2025-Q3-22包销3.0数据示例使用 bean deduction rule expression 保存 rule name=包销3.0 、 rule expression=tcsp==1&&bxsp==1
    、优先级和结果JSON；新增组套类型需给出表达式、优先级和启停状态
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TRD-2025-Q3-22包销3.0数据示例使用bean ded…

## 定义
TRD-2025-Q3-22包销3.0数据示例使用 bean deduction rule expression 保存 rule name=包销3.0 、 rule expression=tcsp==1&&bxsp==1 、优先级和结果JSON；新增组套类型需给出表达式、优先级和启停状态

## 结构
- [bean-deduction-rule-R015] TRD-2025-Q3-22包销3.0数据示例使用`bean_deduction_rule_expression`保存`rule_name=包销3.0`、`rule_expression=tcsp==1&&bxsp==1`、优先级和结果JSON；新增组套类型需给出表达式、优先级和启停状态(来源:TRD-2025-Q3-22-包销3.0设计,业务描述未代码确认,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次6-bean-deduction-rule` |
