---
schema_version: 1
id: FINANCE-RULE-015
type: business-rule
title: 到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与…
domain: finance
tags:
- 到手价试算需要同步使用“类目+商家+店铺”屏蔽规则
- 否则试算可用与正式抵扣会不一致
- 消费
- 扣减
- 使用京豆
- 扣豆
- 强制消费
- 扣负
summary: 到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与正式抵扣会不一致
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
  legacy_id: bean-deduction-rule-R012
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleService.deductionRulePreCalc
  source: TRD-批次3
  repo: bean-deduction-rule
  rule_type: rule
  trigger: TRD-批次3-bean-deduction-rule
  conclusion: 到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与正式抵扣会不一致
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与…

## 定义
到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与正式抵扣会不一致

## 结构
- [bean-deduction-rule-R012] `BeanDeductionRuleService.deductionRulePreCalc`：到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与正式抵扣会不一致(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽,代码已验证BeanDeductionRuleService.deductionRulePreCalc,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次3-bean-deduction-rule` |
