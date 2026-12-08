---
schema_version: 1
id: GLOBAL-RULE-002
type: business-rule
title: global · 卡类型体系（代码权威：SubPropertyTy…
domain: global
tags:
- 卡类型体系
- 代码权威：SubPropertyTypeEnum
- global
- global:卡类型体系（代码权威：SubPropertyTypeEnum）
summary: 卡类型体系（代码权威：SubPropertyTypeEnum） 子资产类型枚举，是卡中台识别卡种的权威来源。字段：subTypeId（资产类型ID）、name（卡名）、cardType（品牌卡判定：1=品类卡，2=品牌卡，-1=资金/聚合类）、bizType（业务类型码）、hongbaoOrg（红包体系名）、isGi…
confidence: tentative
source_refs:
- knowledge/core/global.md#卡类型体系（代码权威：SubPropertyTypeEnum）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:卡类型体系（代码权威：SubPropertyTypeEnum）
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 14
  legacy_end_line: 69
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 卡类型体系（代码权威：SubPropertyTypeEnum）
  conclusion: 卡类型体系（代码权威：SubPropertyTypeEnum） 子资产类型枚举，是卡中台识别卡种的权威来源。字段：subTypeId（资产类型ID）、name（卡名）、cardType（品牌卡判定：1=品类卡，2=品牌卡，-1=资金/聚合类）、bizType（业务类型码）、hongbaoOrg（红包体系名）、isGi…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 卡类型体系（代码权威：SubPropertyTy…

## 定义
卡类型体系（代码权威：SubPropertyTypeEnum） 子资产类型枚举，是卡中台识别卡种的权威来源。字段：subTypeId（资产类型ID）、name（卡名）、cardType（品牌卡判定：1=品类卡，2=品牌卡，-1=资金/聚合类）、bizType（业务类型码）、hongbaoOrg（红包体系名）、isGi…

## 结构
#### 卡类型体系（代码权威：SubPropertyTypeEnum）

> 子资产类型枚举，是卡中台识别卡种的权威来源。字段：subTypeId（资产类型ID）、name（卡名）、cardType（品牌卡判定：1=品类卡，2=品牌卡，-1=资金/聚合类）、bizType（业务类型码）、hongbaoOrg（红包体系名）、isGiftCard（赠品是否礼品卡）。[core:代码分析 SubPropertyTypeEnum.java]

| subTypeId | 卡名（code） | cardType | 是否品牌卡 | bizType | hongbaoOrg | 核心场景/说明 |
|-----------|-------------|----------|-----------|---------|-----------|--------------|
| 3 | E卡 | 1 | 否 | — | — | 通用消费、赠礼（isGiftCard=true）|
| 1080 | 储值卡不含超市卡 | -1 | — | — | — | 储值卡（不含超市卡）|
| 1081 | 超市卡 | 1 | 否 | 7 | JD_CHAO_SHI | 超市品类消费 |
| 1082 | 时尚卡 | 2 | **是** | 9 | Fashion_Card | 时尚品类+品牌入会（需memberId）|
| 1083 | 超市卡册 | -1 | — | — | — | 超市卡册 |
| 1084 | 外卖卡（京东饭卡）| 1 | 否 | 10 | Takeout_Card | 外卖消费、周期充值 |
| 1085 | 健康卡 | 1 | 否 | 11 | Health_Card | 健康品类消费 |
| 1086 | 家装卡 | 1 | 否 | 12 | Decoration_Card | 家装品类消费 |
| 1087 | 图书卡 | 1 | 否 | 13 | Book_Card | 图书品类消费 |
| 1088 | 健康品牌卡 | 2 | **是** | 14 | Brand_Health_Card | 健康品牌入会 |
| 1089 | 外卖品牌卡 | 2 | **是** | 15 | Takeout_Brand_Card | 外卖品牌入会、信用充 |
| 1090 | 员工饭卡 | 1 | 否 | 17 | — | 企业员工福利 |
| 1091 | 企业B饭卡 | 1 | 否 | 18 | — | 企业B端 |
| PZJ | 膨胀金 | -1 | — | — | — | 营销类资产，可升级为E卡 |
| CZJ | 储值金 | -1 | — | — | — | 储值类资产 |
| GWK | 购物卡 | -1 | — | — | — | 通用购物卡 |
| GROUP_MEAL | 聚合卡-饭卡 | 1 | 否 | 0 | — | 聚合卡（饭卡）|
| GROUP_BRAND_MEAL | 聚合卡-饭卡 | 2 | **是** | 0 | — | 聚合卡（品牌饭卡）|

> 注：cardType=2（时尚卡/健康品牌卡/外卖品牌卡/GROUP_BRAND_MEAL）为品牌卡，其余品类卡 cardType=1，资金类（膨胀金/储值金/购物卡/储值卡/超市卡册）cardType=-1。E卡 isGiftCard=true。[core:代码分析 SubPropertyTypeEnum.java]
>
> 月卡（超级月卡权益包）不在 SubPropertyTypeEnum 中，作为顶层资产类型 PropertyType=4 管理（见下表）。[core:代码分析 PropertyTypeEnum.java]

##### 顶层资产类型（PropertyTypeEnum）

> 顶层资产分类，与 SubPropertyTypeEnum 是不同维度。**注意：type=3 是「购物卡」，但 subTypeId=3 是「E卡」——type 与 subTypeId 含义不同，不可混用。** [core:代码分析 PropertyTypeEnum.java]

| type | 名称 |
|------|------|
| 1 | 京豆 |
| 2 | 红包 |
| 3 | 购物卡 |
| 4 | 月卡 |
| 5 | E卡 |

##### 红包细分类型（PropertyCategoryEnum）

> 红包（PropertyType=2）下的细分体系。[core:代码分析 PropertyCategoryEnum.java]

| type | 名称 | 归属资产 |
|------|------|---------|
| RetailHongBao | 零售红包 | 红包（HONG_BAO）|
| BaiTiaoHongBao | 白条红包 | 红包（HONG_BAO）|

##### 品牌卡与 E卡互斥合并（E_WALMART）

品牌卡（沃尔玛卡）与 E卡不可同时选中，查询/选卡时合并为 `E_WALMART`，沃尔玛卡展示在前。[core:代码分析 QueryVirtualCardService.java 合并逻辑注释]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#卡类型体系（代码权威：SubPropertyTypeEnum）` |
