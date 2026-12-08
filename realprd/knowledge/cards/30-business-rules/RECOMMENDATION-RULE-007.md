---
schema_version: 1
id: RECOMMENDATION-RULE-007
type: business-rule
title: recommendation · 购物卡各卡种激励系统参数映射
domain: recommendation
tags:
- 购物卡各卡种激励系统参数映射
- recommendation
- recommendation:购物卡各卡种激励系统参数映射
summary: 购物卡各卡种激励系统参数映射 brandType=4 的购物卡共用同一组策略类（ShoppingCardRechargeInfoStrategy 等），各卡种通过不同 positionCode 调激励系统获取各自档位配置。具体走固定/贴边/算法哪种策略取决于试金石实验和DUCC场景配置，代码层面不硬编码。[来源:代码…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#购物卡各卡种激励系统参数映射
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:购物卡各卡种激励系统参数映射
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 89
  legacy_end_line: 110
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 购物卡各卡种激励系统参数映射
  conclusion: 购物卡各卡种激励系统参数映射 brandType=4 的购物卡共用同一组策略类（ShoppingCardRechargeInfoStrategy 等），各卡种通过不同 positionCode 调激励系统获取各自档位配置。具体走固定/贴边/算法哪种策略取决于试金石实验和DUCC场景配置，代码层面不硬编码。[来源:代码…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 购物卡各卡种激励系统参数映射

## 定义
购物卡各卡种激励系统参数映射 brandType=4 的购物卡共用同一组策略类（ShoppingCardRechargeInfoStrategy 等），各卡种通过不同 positionCode 调激励系统获取各自档位配置。具体走固定/贴边/算法哪种策略取决于试金石实验和DUCC场景配置，代码层面不硬编码。[来源:代码…

## 结构
#### 购物卡各卡种激励系统参数映射

> brandType=4 的购物卡共用同一组策略类（ShoppingCardRechargeInfoStrategy 等），各卡种通过不同 positionCode 调激励系统获取各自档位配置。具体走固定/贴边/算法哪种策略取决于试金石实验和DUCC场景配置，代码层面不硬编码。[来源:代码分析 RechargeActivityTypeEnum.java + PM确认 2026-06-12]

| 卡种 | subTypeId | positionCode（即买即用） | positionCode（商详卡权益） | 备注 |
|------|-----------|----------------------|----------------------|------|
| 超市卡 | 1081 | 3 (JMJY) | 7 (CardRight) | 普通充值positionCode=1只查询不充值 |
| 时尚卡 | 1082 | 5 | — | — |
| 外卖卡 | 1084 | 8 | — | — |
| 健康卡 | 1085 | 9 | — | — |
| 家装卡 | 1086 | 11 | — | — |
| 图书卡 | 1087 | 13 | — | — |
| 健康品牌卡 | 1088 | 9 | — | 与健康卡共用positionCode |
| 外卖品牌卡 | 1089 | 8 | — | 与外卖卡共用positionCode |
| E卡 | 3 | 32（不走激励） | — | 走礼品卡系统 queryGiftCardPromotionInfo；2026-11 新增小金库充超市卡渠道（见下） |

> **positionCode 有 V2/膨胀金变体，需 (positionCode + cardTypeCode) 联合定位**（`getRechargeActivityTypeEnumByPositionCodeAndCardType`）：超市普通充V2 `mktNormalRechargeV2`(pos15)、超市转赠 `marketProTransferRecharge`(pos16)、时尚膨胀金转 `fashionExpansionTransferRecharge`(pos6)、健康膨胀金转 pos10、家装膨胀金转 pos12、图书膨胀金转 pos14。上表 positionCode 为各卡种基础即买即用值，同一 positionCode 会被多卡种/活动变体复用。注意：超市『送礼』与普通充值共用 pos1（V2 时 pos15），靠 actCode=5 区分，无独立 pos2。[core:代码分析 RechargeActivityTypeEnum.java]

##### 小金库充超市卡（2026-11 新增枚举）

- `RechargeActivityTypeEnum` 新增 `CASHBOX_MARKET_RECHARGE`("cashboxMarketRecharge", positionCode=17, actCode=5, cardTypeCode=1, orderTypeCode=16, orderChannel=SUPER_MARKET_XJK, orderBusiness="7", subType=1081 超市卡, riskSceneType=1, businessType=7)，支持 PRE_ALLOCATE/CANCEL_PRE_ALLOCATE/ORDER/GET_URL/SEND_UPDATE_MSG。`ExportRechargeActivityTypeEnum` 同步新增。这是第5个超市卡充值变体渠道（小金库），与普通 pos1/V2 pos15（actCode null）、送礼 pos1/pos15（actCode=5）、pro转充 pos16 并列，按 (positionCode=17 + cardType) 联合定位。BRD 提『小金库充值』现状已有枚举承载 [core:代码分析 2026-11 RechargeActivityTypeEnum.java:310-315, ExportRechargeActivityTypeEnum.java:43]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#购物卡各卡种激励系统参数映射` |
