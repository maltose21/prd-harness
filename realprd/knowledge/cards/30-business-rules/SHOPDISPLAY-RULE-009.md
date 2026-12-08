---
schema_version: 1
id: SHOPDISPLAY-RULE-009
type: business-rule
title: shop-display · 9. 出参字段（PropertyVO…
domain: shop-display
tags:
- '9.'
- 出参字段
- PropertyVO
- 展示语义
- shop-display
- shop-display:9. 出参字段（PropertyVO 展示语义）
summary: 9. 出参字段（PropertyVO 展示语义） 商详详情/列表统一返回 PropertyVO ，PropertyDetailResultVO 包裹 property（单卡）+ propertyVOList（多卡）+ transactionRecordList
  + extMap。关键展示字段（[core:代码分析 P…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#9. 出参字段（PropertyVO 展示语义）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:9. 出参字段（PropertyVO 展示语义）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 208
  legacy_end_line: 238
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 9. 出参字段（PropertyVO 展示语义）
  conclusion: 9. 出参字段（PropertyVO 展示语义） 商详详情/列表统一返回 PropertyVO ，PropertyDetailResultVO 包裹 property（单卡）+ propertyVOList（多卡）+
    transactionRecordList + extMap。关键展示字段（[core:代码分析 P…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 9. 出参字段（PropertyVO…

## 定义
9. 出参字段（PropertyVO 展示语义） 商详详情/列表统一返回 PropertyVO ，PropertyDetailResultVO 包裹 property（单卡）+ propertyVOList（多卡）+ transactionRecordList + extMap。关键展示字段（[core:代码分析 P…

## 结构
#### 9. 出参字段（PropertyVO 展示语义）

商详详情/列表统一返回 `PropertyVO`，PropertyDetailResultVO 包裹 property（单卡）+ propertyVOList（多卡）+ transactionRecordList + extMap。关键展示字段（[core:代码分析 PropertyVO.java 14-368]，赋值见 convertCardDetailInfoDTO2PropertyVO/1133-1217）：

| 字段 | 业务含义 |
|------|---------|
| id / key | 卡号 / 卡密 |
| memberId | 礼品卡唯一标识（我京查店铺列表用） |
| typeId / subTypeId / subTypeName | 资产类型 / 子类型 / 子类型名（卡品牌名） |
| balance | 总余额 = 本金余额 + 赠金余额 |
| principalBalance | 本金余额（直接取本金余额字段；canRefundAmount/canNotRefundAmount 各自独立取值，非"本金=可退+不可退"加总） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertCardDetailInfoDTO2PropertyVO/1143-1150] |
| subBalance | 赠金余额（giveAmountTotal） |
| canRefundAmount / canNotRefundAmount | 可退本金 / 不可退本金 |
| acceptPrincipalBalance / acceptBonusBalance | 受赠本金余额 / 受赠赠金余额 |
| usedGiftAmount / unUsedGiftAmount / nonRefundableGiftAmount | 已用赠金 / 未用赠金 / 不可退赠金 |
| canRefundFeeAmount / canNotRefundFeeAmount | 可退费项 / 不可退费项 |
| subPropertyDetailVOList | 子资产（赠金）明细，按过期时间(timeEnd)升序排序 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertCardDetailInfoDTO2PropertyVO/1167-1176] |
| subPropertyGroupByExpireDateVoList | 按到期日(yyyy-MM-dd)分组的赠金金额汇总 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java handleSubPropertyGroupByDateAfterSort/1260-1287] |
| balanceComponentVoList | 余额组成（含转赠次数 transferCnt） |
| exchangeUrl / propertyDetailsUrl / subPropertyListUrl | 去使用链接 / 明细页链接 / 子资产列表页链接 |
| showIcon / showStyle / logoUrl / brandPicUrl | 类型图标 / 底色 / logo / 品牌图 |
| ableDesc / disableDesc | 可用范围描述 / 不可用范围描述 |
| resource / uuid | 资产来源(LPK 礼品卡/EXPANSION 膨胀金) / 唯一标识(resource_id) |
| propertyVoGroupList | 多卡聚合结构（多张饭卡聚合） |
| memberSubType | 卡品牌子类型（识别信用饭卡） |

子卡过滤规则：用户未开过卡(openCard=false) 且无赠金 → 不返回该子卡。 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java convertCardDetailInfoDTO2PropertyVO/1206-1209]
本金过期详情：仅当本金有 expireSoonCardInfoDTO（最近过期时间+金额）时，才追加本金自身的 SubPropertyDetailVO（createSelfDetailVO）。 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1181-1184, createSelfDetailVO/1490-1508]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#9. 出参字段（PropertyVO 展示语义）` |
