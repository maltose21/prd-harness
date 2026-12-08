---
schema_version: 1
id: FINANCE-RULE-016
type: business-rule
title: bean-deduction-rule · business-ru…（4）
domain: finance
tags:
- business-rules
- TRD-批次6-bean-deduction-rule
- finance
- bean-deduction-rule:business-rules#TRD-批次6-bean-deduction-rule
summary: '[TRD-批次6-bean-deduction-rule] - [bean-deduction-rule-R013] CategorysController.save ：抵扣平台类目/组套规则保存时会做参数校验、查询已有类目并在事务内更新或新增；包销3.0配置化需求不能绕过平台规则保存链路直接改库(来源:TRD-20…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次6-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:business-rules#TRD-批次6-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: bean-deduction-rule
  rule_type: section
  trigger: TRD-批次6-bean-deduction-rule
  conclusion: '[TRD-批次6-bean-deduction-rule] - [bean-deduction-rule-R013] CategorysController.save ：抵扣平台类目/组套规则保存时会做参数校验、查询已有类目并在事务内更新或新增；包销3.0配置化需求不能绕过平台规则保存链路直接改库(来源:TRD-20…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · business-ru…（4）

## 定义
[TRD-批次6-bean-deduction-rule] - [bean-deduction-rule-R013] CategorysController.save ：抵扣平台类目/组套规则保存时会做参数校验、查询已有类目并在事务内更新或新增；包销3.0配置化需求不能绕过平台规则保存链路直接改库(来源:TRD-20…

## 结构
#### [TRD-批次6-bean-deduction-rule]

- [bean-deduction-rule-R013] `CategorysController.save`：抵扣平台类目/组套规则保存时会做参数校验、查询已有类目并在事务内更新或新增；包销3.0配置化需求不能绕过平台规则保存链路直接改库(来源:TRD-2025-Q3-22-包销3.0设计,代码已验证CategorysController.save,last_verified:2026-09-06)。
- [bean-deduction-rule-R014] TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算，根据规则表达式识别组套并执行屏蔽逻辑；真自营、包销3.0与指数商品的抵扣屏蔽逻辑应走统一配置化规则(来源:TRD-2025-Q3-22-包销3.0新架构,业务描述未代码确认,last_verified:2026-09-06)。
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
