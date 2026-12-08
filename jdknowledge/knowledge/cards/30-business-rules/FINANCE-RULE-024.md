---
schema_version: 1
id: FINANCE-RULE-024
type: business-rule
title: bean-deduction-rule · common-risk…
domain: finance
tags:
- common-risks
- 易错点
- finance
- bean-deduction-rule:common-risks#易错点
summary: 易错点 - BeanDeductionRuleService.buildCanNotUseResult ：不可用豆有专门结果，PRD 要展示具体不可用原因而非泛化失败。 - BeanDeductionRuleService.calcUpperLimit
  ：上限计算是资损关键，新增抵扣口径必须校验上限。 - BeanD…
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:common-risks#易错点
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - BeanDeductionRuleService.buildCanNotUseResult ：不可用豆有专门结果，PRD 要展示具体不可用原因而非泛化失败。 - BeanDeductionRuleService.calcUpperLimit
    ：上限计算是资损关键，新增抵扣口径必须校验上限。 - BeanD…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · common-risk…

## 定义
易错点 - BeanDeductionRuleService.buildCanNotUseResult ：不可用豆有专门结果，PRD 要展示具体不可用原因而非泛化失败。 - BeanDeductionRuleService.calcUpperLimit ：上限计算是资损关键，新增抵扣口径必须校验上限。 - BeanD…

## 结构
#### 易错点

- `BeanDeductionRuleService.buildCanNotUseResult`：不可用豆有专门结果，PRD 要展示具体不可用原因而非泛化失败。
- `BeanDeductionRuleService.calcUpperLimit`：上限计算是资损关键，新增抵扣口径必须校验上限。
- `BeanDeductionRuleCommonService.beanFeesSplit`：分摊结果影响退款和对账，不能只保留总抵扣额。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/common-risks.md#易错点` |
