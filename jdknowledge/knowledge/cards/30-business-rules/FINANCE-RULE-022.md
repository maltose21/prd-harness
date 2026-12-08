---
schema_version: 1
id: FINANCE-RULE-022
type: business-rule
title: bean-deduction-rule · business-ru…（6）
domain: finance
tags:
- business-rules
- 代码同步2026-11-bean-deduction-rule
- finance
- bean-deduction-rule:business-rules#代码同步2026-11-bean-deduction-rule
summary: '[代码同步2026-11-bean-deduction-rule] - [bean-deduction-rule-R017] QlExpressUtil.execute ：抵扣规则表达式只支持上下文变量比较与逻辑运算（如类目、商家、用户标记字段间的
  ==/!=/ /</&&/ ），表达式引擎已开启危险方法黑名单，调用…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#代码同步2026-11-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:business-rules#代码同步2026-11-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 37
  legacy_end_line: 39
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  rule_type: section
  trigger: 代码同步2026-11-bean-deduction-rule
  conclusion: '[代码同步2026-11-bean-deduction-rule] - [bean-deduction-rule-R017] QlExpressUtil.execute ：抵扣规则表达式只支持上下文变量比较与逻辑运算（如类目、商家、用户标记字段间的
    ==/!=/ /</&&/ ），表达式引擎已开启危险方法黑名单，调用…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · business-ru…（6）

## 定义
[代码同步2026-11-bean-deduction-rule] - [bean-deduction-rule-R017] QlExpressUtil.execute ：抵扣规则表达式只支持上下文变量比较与逻辑运算（如类目、商家、用户标记字段间的 ==/!=/ /</&&/ ），表达式引擎已开启危险方法黑名单，调用…

## 结构
#### [代码同步2026-11-bean-deduction-rule]

- [bean-deduction-rule-R017] `QlExpressUtil.execute`：抵扣规则表达式只支持上下文变量比较与逻辑运算（如类目、商家、用户标记字段间的 ==/!=/>/</&&/||），表达式引擎已开启危险方法黑名单，调用 Java 方法、反射加载类、执行系统命令等会被直接拒绝执行；新增屏蔽/组套等规则维度的 PRD 只能给字段比较式表达式，不能引入方法调用或脚本能力(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#代码同步2026-11-bean-deduction-rule` |
