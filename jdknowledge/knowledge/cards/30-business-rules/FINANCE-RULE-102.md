---
schema_version: 1
id: FINANCE-RULE-102
type: business-rule
title: 挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SK…
domain: finance
tags:
- 挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时
- 必须保留SKU维度拆分和回滚验证
- 不得只按整单金额判断
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SKU维度拆分和回滚验证，不得只按整单金额判断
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
  legacy_id: jingbean-core-R010
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit
  source: TRD-批次3
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次3-jingbean-core
  conclusion: 挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SKU维度拆分和回滚验证，不得只按整单金额判断
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SK…

## 定义
挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SKU维度拆分和回滚验证，不得只按整单金额判断

## 结构
- [jingbean-core-R010] `JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit`：挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SKU维度拆分和回滚验证，不得只按整单金额判断(来源:TRD-2025-Q4-抵扣问题修复,代码已验证JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core` |
