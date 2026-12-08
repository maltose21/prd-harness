---
schema_version: 1
id: FINANCE-RULE-002
type: business-rule
title: 到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果
domain: finance
tags:
- 到手价试算按一单一品一件预估
- 复杂购物车不能直接套单品结果
- 消费
- 扣减
- 抵扣
- 使用京豆
- 扣豆
- 强制消费
summary: 到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果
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
  legacy_id: bean-deduction-rule-R001
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleCommonService.deductionRulePreCalc
  source: code
  repo: bean-deduction-rule
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果

## 定义
到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果

## 结构
- [bean-deduction-rule-R001] `BeanDeductionRuleCommonService.deductionRulePreCalc`：到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#业务规则要点` |
