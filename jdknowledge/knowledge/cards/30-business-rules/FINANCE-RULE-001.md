---
schema_version: 1
id: FINANCE-RULE-001
type: business-rule
title: bean-deduction-rule · business-ru…
domain: finance
tags:
- business-rules
- 业务规则要点
- finance
- bean-deduction-rule:business-rules#业务规则要点
summary: 业务规则要点 - [bean-deduction-rule-R001] BeanDeductionRuleCommonService.deductionRulePreCalc ：到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果(last
  verified:2026-11-02)。 - [bean-deduc…
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [bean-deduction-rule-R001] BeanDeductionRuleCommonService.deductionRulePreCalc ：到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果(last
    verified:2026-11-02)。 - [bean-deduc…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · business-ru…

## 定义
业务规则要点 - [bean-deduction-rule-R001] BeanDeductionRuleCommonService.deductionRulePreCalc ：到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果(last verified:2026-11-02)。 - [bean-deduc…

## 结构
#### 业务规则要点

- [bean-deduction-rule-R001] `BeanDeductionRuleCommonService.deductionRulePreCalc`：到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果(last_verified:2026-11-02)。
- [bean-deduction-rule-R002] `BeanDeductionRuleCommonService.beanFeesSplit`：京豆抵扣金额会按费用项分摊，结算需求需写清费项口径(last_verified:2026-11-02)。
- [bean-deduction-rule-R003] `BeanDeductionRuleCommonService.allocateBeanAmountToFeeTypes`：费用分摊按不同费类型拆分，退款/对账必须保留拆分明细(last_verified:2026-11-02)。
- [bean-deduction-rule-R004] `BeanDeductionRuleShopService.checkUserBeanBalanceInfos`：用户余额不足启用豆量时整体不可用，前端展示要区分规则不可用和余额不足(last_verified:2026-11-02)。
- [bean-deduction-rule-R005] `BeanDeductionRuleShopService.checkCompanyBeanBalanceInfos`：公司专属豆也会参与启用豆量校验，企业/专属豆需求需单列(last_verified:2026-11-02)。
- [bean-deduction-rule-R006] `BeanDeductionRuleService.calOverSea`：全球购商品可用豆需调用 OCS 校验，跨境场景不能只看本地规则(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#业务规则要点` |
