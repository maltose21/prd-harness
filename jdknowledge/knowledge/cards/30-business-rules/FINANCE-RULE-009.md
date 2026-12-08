---
schema_version: 1
id: FINANCE-RULE-009
type: business-rule
title: bean-deduction-rule · business-ru…（3）
domain: finance
tags:
- business-rules
- TRD-批次3-bean-deduction-rule
- finance
- bean-deduction-rule:business-rules#TRD-批次3-bean-deduction-rule
summary: '[TRD-批次3-bean-deduction-rule] - [bean-deduction-rule-R007] BeanDeductionRuleCommonService.deductionRuleCalc ：抵扣规则计算统一入口按站点分发到主站、京喜/云站点或B商场逻辑，送礼/小额/店铺屏蔽PRD都应先明确…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#TRD-批次3-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:business-rules#TRD-批次3-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 18
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: bean-deduction-rule
  rule_type: section
  trigger: TRD-批次3-bean-deduction-rule
  conclusion: '[TRD-批次3-bean-deduction-rule] - [bean-deduction-rule-R007] BeanDeductionRuleCommonService.deductionRuleCalc
    ：抵扣规则计算统一入口按站点分发到主站、京喜/云站点或B商场逻辑，送礼/小额/店铺屏蔽PRD都应先明确…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · business-ru…（3）

## 定义
[TRD-批次3-bean-deduction-rule] - [bean-deduction-rule-R007] BeanDeductionRuleCommonService.deductionRuleCalc ：抵扣规则计算统一入口按站点分发到主站、京喜/云站点或B商场逻辑，送礼/小额/店铺屏蔽PRD都应先明确…

## 结构
#### [TRD-批次3-bean-deduction-rule]

- [bean-deduction-rule-R007] `BeanDeductionRuleCommonService.deductionRuleCalc`：抵扣规则计算统一入口按站点分发到主站、京喜/云站点或B商场逻辑，送礼/小额/店铺屏蔽PRD都应先明确站点和渠道(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleCommonService.deductionRuleCalc,last_verified:2026-09-06)。
- [bean-deduction-rule-R008] `BeanDeductionRuleService.deductionRuleCalc`：主站抵扣正式计算会读取SKU、用户和规则结果，J域需求不能只给订单总金额，必须保留SKU粒度输入(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleService.deductionRuleCalc,last_verified:2026-09-06)。
- [bean-deduction-rule-R009] `BeanDeductionRuleService.calOverSea`：全球购通过独立分支处理`isOverseaPurchase`，送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleService.calOverSea,last_verified:2026-09-06)。
- [bean-deduction-rule-R010] `VenderIdsController.save`：商家/店铺屏蔽配置保存时会校验入参、判断有效记录并同步维护规则表达式，不能只改管理页面不更新规则表达式(来源:TRD-2025-Q2-5-店铺维度抵扣屏蔽,代码已验证VenderIdsController.save,last_verified:2026-09-06)。
- [bean-deduction-rule-R011] `RuleRunnerCommonServiceV1.deductionFilterErrMsg`：SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展需补齐店铺维度不可用提示(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽,代码已验证RuleRunnerCommonServiceV1.deductionFilterErrMsg,last_verified:2026-09-06)。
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
