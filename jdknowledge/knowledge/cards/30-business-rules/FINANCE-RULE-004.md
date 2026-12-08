---
schema_version: 1
id: FINANCE-RULE-004
type: business-rule
title: 费用分摊按不同费类型拆分，退款/对账必须保留拆分明细
domain: finance
tags:
- 费用分摊按不同费类型拆分
- 退款/对账必须保留拆分明细
- 消费
- 扣减
- 抵扣
- 使用京豆
- 扣豆
- 强制消费
summary: 费用分摊按不同费类型拆分，退款/对账必须保留拆分明细
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule-R003
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleCommonService.allocateBeanAmountToFeeTypes
  source: code
  repo: bean-deduction-rule
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 费用分摊按不同费类型拆分，退款/对账必须保留拆分明细
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 费用分摊按不同费类型拆分，退款/对账必须保留拆分明细

## 定义
费用分摊按不同费类型拆分，退款/对账必须保留拆分明细

## 结构
- [bean-deduction-rule-R003] `BeanDeductionRuleCommonService.allocateBeanAmountToFeeTypes`：费用分摊按不同费类型拆分，退款/对账必须保留拆分明细(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#业务规则要点` |
