---
schema_version: 1
id: FINANCE-RULE-029
type: business-rule
title: bean-deduction-rule · data-model…（3）
domain: finance
tags:
- data-model
- TRD-批次3-bean-deduction-rule
- finance
- bean-deduction-rule:data-model#TRD-批次3-bean-deduction-rule
summary: '[TRD-批次3-bean-deduction-rule] - BeanDeductionRuleReq.extMap.calculationMode ：送礼TRD定义 1=所有SKU可用豆求和 、 2=取所有SKU最小可用豆
  ，当前源码未定位该字段，写PRD需标注待研发确认(来源:TRD-2025-Q1-07-送礼…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/data-model.md#TRD-批次3-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:data-model#TRD-批次3-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: bean-deduction-rule
  rule_type: section
  trigger: TRD-批次3-bean-deduction-rule
  conclusion: '[TRD-批次3-bean-deduction-rule] - BeanDeductionRuleReq.extMap.calculationMode ：送礼TRD定义 1=所有SKU可用豆求和 、 2=取所有SKU最小可用豆
    ，当前源码未定位该字段，写PRD需标注待研发确认(来源:TRD-2025-Q1-07-送礼…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · data-model…（3）

## 定义
[TRD-批次3-bean-deduction-rule] - BeanDeductionRuleReq.extMap.calculationMode ：送礼TRD定义 1=所有SKU可用豆求和 、 2=取所有SKU最小可用豆 ，当前源码未定位该字段，写PRD需标注待研发确认(来源:TRD-2025-Q1-07-送礼…

## 结构
#### [TRD-批次3-bean-deduction-rule]

- `BeanDeductionRuleReq.extMap.calculationMode`：送礼TRD定义`1=所有SKU可用豆求和`、`2=取所有SKU最小可用豆`，当前源码未定位该字段，写PRD需标注待研发确认(来源:TRD-2025-Q1-07-送礼京豆接口)。
- `BeanDeductionRuleReq.extMap.isOverseaPurchase`：全球购标识已在当前源码中存在，旧TRD要求其与`calculationMode=2`互斥，需单独验收错误提示(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleReq)。
- `SkuInfo.properties.shopId`：2026店铺屏蔽要求商品属性map新增店铺ID，用于生成/命中`shopId==xxx`规则表达式(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽)。
- `bean_deduction_venderids.type`：2026设计要求在商家屏蔽表上新增`type`字段，枚举`VENDER_ID/SHOP_ID`且默认商家(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽)。
- `RuleDetail.actualEnableAmount`：小额灵活抵扣要求实物启用金额支持两位小数，当前规则域对象使用`BigDecimal`承载(来源:TRD-2025-Q3-15-小额灵活抵扣,代码已验证RuleDetail.actualEnableAmount)。
- `DeductionRuleResult.lowerEnableAmount`：抵扣计算出参会回传最低启用金额，前端解释“订单金额小于启用金额”时应使用该字段口径(来源:TRD-2025-Q1-07-送礼京豆自测,代码已验证DeductionRuleResult.lowerEnableAmount)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/data-model.md#TRD-批次3-bean-deduction-rule` |
