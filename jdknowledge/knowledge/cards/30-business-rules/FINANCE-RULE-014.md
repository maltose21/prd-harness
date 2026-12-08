---
schema_version: 1
id: FINANCE-RULE-014
type: business-rule
title: SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展…
domain: finance
tags:
- SKU命中类目/商家等屏蔽时会返回不可用原因
- 2026店铺屏蔽扩展需补齐店铺维度不可用提示
- 消费
- 扣减
- 抵扣
- 使用京豆
- 扣豆
- 强制消费
summary: SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展需补齐店铺维度不可用提示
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
  legacy_id: bean-deduction-rule-R011
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: RuleRunnerCommonServiceV1.deductionFilterErrMsg
  source: TRD-批次3
  repo: bean-deduction-rule
  rule_type: rule
  trigger: TRD-批次3-bean-deduction-rule
  conclusion: SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展需补齐店铺维度不可用提示
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展…

## 定义
SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展需补齐店铺维度不可用提示

## 结构
- [bean-deduction-rule-R011] `RuleRunnerCommonServiceV1.deductionFilterErrMsg`：SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展需补齐店铺维度不可用提示(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽,代码已验证RuleRunnerCommonServiceV1.deductionFilterErrMsg,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次3-bean-deduction-rule` |
