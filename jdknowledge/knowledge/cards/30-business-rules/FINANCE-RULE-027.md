---
schema_version: 1
id: FINANCE-RULE-027
type: business-rule
title: bean-deduction-rule · data-model…
domain: finance
tags:
- data-model
- 关键数据对象
- finance
- bean-deduction-rule:data-model#关键数据对象
summary: 关键数据对象 - RuleDetail/UserRuleDetail：规则明细和用户规则。 - BeanDeductionRulePreCalcResponse/SkuDeductionResponse：试算和 SKU 维度结果。
  - BeanFeesSplitResponse/RuleResultDetail：费用…
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/data-model.md#关键数据对象
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:data-model#关键数据对象
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/data-model.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  rule_type: section
  trigger: 关键数据对象
  conclusion: 关键数据对象 - RuleDetail/UserRuleDetail：规则明细和用户规则。 - BeanDeductionRulePreCalcResponse/SkuDeductionResponse：试算和 SKU
    维度结果。 - BeanFeesSplitResponse/RuleResultDetail：费用…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · data-model…

## 定义
关键数据对象 - RuleDetail/UserRuleDetail：规则明细和用户规则。 - BeanDeductionRulePreCalcResponse/SkuDeductionResponse：试算和 SKU 维度结果。 - BeanFeesSplitResponse/RuleResultDetail：费用…

## 结构
#### 关键数据对象

- RuleDetail/UserRuleDetail：规则明细和用户规则。
- BeanDeductionRulePreCalcResponse/SkuDeductionResponse：试算和 SKU 维度结果。
- BeanFeesSplitResponse/RuleResultDetail：费用分摊结果。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/data-model.md#关键数据对象` |
