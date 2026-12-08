---
schema_version: 1
id: FINANCE-RULE-012
type: business-rule
title: 全球购通过独立分支处理isOverseaPurchase，送礼最小…
domain: finance
tags:
- 全球购通过独立分支处理isOverseaPurchase
- 送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收
- 消费
- 扣减
- 抵扣
- 使用京豆
- 扣豆
- 强制消费
summary: 全球购通过独立分支处理 isOverseaPurchase ，送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次3-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule-R009
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleService.calOverSea
  source: TRD-批次3
  repo: bean-deduction-rule
  rule_type: rule
  trigger: TRD-批次3-bean-deduction-rule
  conclusion: 全球购通过独立分支处理 isOverseaPurchase ，送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 全球购通过独立分支处理isOverseaPurchase，送礼最小…

## 定义
全球购通过独立分支处理 isOverseaPurchase ，送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收

## 结构
- [bean-deduction-rule-R009] `BeanDeductionRuleService.calOverSea`：全球购通过独立分支处理`isOverseaPurchase`，送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleService.calOverSea,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次3-bean-deduction-rule` |
