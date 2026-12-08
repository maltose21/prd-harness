---
schema_version: 1
id: MYCARDS-RULE-009
type: business-rule
title: my-cards · 十、核心数据模型（出参 VO）
domain: my-cards
tags:
- 十
- 核心数据模型
- 出参
- VO
- my-cards
- my-cards:十、核心数据模型（出参 VO）
summary: 十、核心数据模型（出参 VO） 10.1 PropertyGroupVO（汇总出参） amount（总金额）、count（总数量）、subType、propertyGroupBySubType（Map<subType, PropertyGroupBySubTypeVo{subType,
  balance} ）。[cor…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#十、核心数据模型（出参 VO）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:十、核心数据模型（出参 VO）
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 377
  legacy_end_line: 398
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 十、核心数据模型（出参 VO）
  conclusion: 十、核心数据模型（出参 VO） 10.1 PropertyGroupVO（汇总出参） amount（总金额）、count（总数量）、subType、propertyGroupBySubType（Map<subType,
    PropertyGroupBySubTypeVo{subType, balance} ）。[cor…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 十、核心数据模型（出参 VO）

## 定义
十、核心数据模型（出参 VO） 10.1 PropertyGroupVO（汇总出参） amount（总金额）、count（总数量）、subType、propertyGroupBySubType（Map<subType, PropertyGroupBySubTypeVo{subType, balance} ）。[cor…

## 结构
#### 十、核心数据模型（出参 VO）

##### 10.1 PropertyGroupVO（汇总出参）
amount（总金额）、count（总数量）、subType、propertyGroupBySubType（Map<subType, PropertyGroupBySubTypeVo{subType, balance}>）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 146-153, 230-264]

##### 10.2 PropertyVO（列表/详情出参，关键字段）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1133-1216]
- 标识：id、memberId、pin、key、typeId(=3)、subTypeId、subTypeName、uuid、activityId、vendorId、cardBrandId、ruleId/ruleName
- 金额：principalBalance（本金）、subBalance（赠金）、balance（= 本金 + 赠金）、acceptBonusBalance（收礼红包）、acceptPrincipalBalance、usedGiftAmount/unUsedGiftAmount/nonRefundableGiftAmount
- 退款：canRefundAmount、canNotRefundAmount、canRefundFeeAmount、canNotRefundFeeAmount、refundReasonCode
- 展示：state、ableDesc/disableDesc、showIcon、showStyle、logoUrl、brandPicUrl、exchangeUrl、rechargeUrl、propertyDetailsUrl、subPropertyListUrl
- 明细/子结构：subPropertyDetailVOList（按过期时间排序、按日期分组 subPropertyGroupByExpireDateVoList）、balanceComponentVoList（金额组成+转赠次数）、deductionDetailVoList、propertyVoGroupList（聚合卡子卡）
- **子卡过滤特例**：子卡未开卡（openCard=false）且无赠金 → 不返回。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1203-1213]

##### 10.3 PropertyDetailResultVO（详情出参容器）
property（单卡 PropertyVO）、transactionRecordList（PageResult<TransactionRecordVO>）、extMap（扩展信息）、propertyVOList（批量场景）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 463-478, 526-529]

##### 10.4 TransactionRecordVO（流水）
amount、transactionTime、orderId、remark、type、transactionType、fundsType、subType、categoryType、extMap（含赠金 giverPin、转赠场景、红包过期时间等）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1090-1125, 891-908]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#十、核心数据模型（出参 VO）` |
