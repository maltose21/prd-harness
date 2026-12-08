---
schema_version: 1
id: FINANCE-RULE-103
type: business-rule
title: 指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道…
domain: finance
tags:
- 指数国补与抵扣修复会依赖规则计算+拆分链路
- PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R011
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleBaseService.deductionRuleCalcAndSplit
  source: TRD-批次3
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次3-jingbean-core
  conclusion: 指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道…

## 定义
指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径

## 结构
- [jingbean-core-R011] `BeanDeductionRuleBaseService.deductionRuleCalcAndSplit`：指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径(来源:TRD-2025-Q3-16-指数国补设计,代码已验证BeanDeductionRuleBaseService.deductionRuleCalcAndSplit,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core` |
