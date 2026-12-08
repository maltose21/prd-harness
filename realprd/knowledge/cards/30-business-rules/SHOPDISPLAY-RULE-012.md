---
schema_version: 1
id: SHOPDISPLAY-RULE-012
type: business-rule
title: shop-display · 12. E 卡 / 沃尔玛卡分页查询…
domain: shop-display
tags:
- '12.'
- E
- 卡
- 沃尔玛卡分页查询
- QueryVirtualCardService
- shop-display
- shop-display:12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService）
summary: 12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService） [core:代码分析 QueryVirtualCardService.java doBusiness/56-94] E 卡与购物卡是两条不同路径，本接口走
  E 卡侧（含沃尔玛品牌卡）。 - 入参校验：page(pageIndex/…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 303
  legacy_end_line: 352
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService）
  conclusion: 12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService） [core:代码分析 QueryVirtualCardService.java doBusiness/56-94] E 卡与购物卡是两条不同路径，本接口走
    E 卡侧（含沃尔玛品牌卡）。 - 入参校验：page(pageIndex/…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 12. E 卡 / 沃尔玛卡分页查询…

## 定义
12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService） [core:代码分析 QueryVirtualCardService.java doBusiness/56-94] E 卡与购物卡是两条不同路径，本接口走 E 卡侧（含沃尔玛品牌卡）。 - 入参校验：page(pageIndex/…

## 结构
#### 12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService）

[core:代码分析 QueryVirtualCardService.java doBusiness/56-94]
> E 卡与购物卡是两条不同路径，本接口走 E 卡侧（含沃尔玛品牌卡）。
- 入参校验：page(pageIndex/pageSize)、originId、businessEnv.pin、products、queryCount、queryType 必填；queryType 为 3 或 10000（含沃尔玛卡）时 cardListPageFirstTime（进结算页次数）必填 [core:代码分析 QueryVirtualCardService.java checkParam/34-53]
- 按 `QueryTypeEnum.getAdapters()` 决定要执行的查询策略集合，逐个执行后合并 [core:代码分析 QueryVirtualCardService.java doBusiness/64-93]
- **E 卡+沃尔玛合并为 E_WALMART，沃尔玛卡展示在前**：先追加沃尔玛结果再追加 E 卡结果；沃尔玛的全局可用/不可用 SKU 不并入 E 卡 [core:代码分析 QueryVirtualCardService.java mergeEcardAndWalmartResult/179-208, appendVirtualCardResult/218-245]
- 领货码(COLLAR)、福粒(FULI) 结果各自映射到独立计数/金额字段

##### QueryTypeEnum（分页查询类型，可用维度 available：1 可用 / 0 不可用 / -1 全部）
[core:代码分析 QueryTypeEnum.java 14-40]

| code | 含义 | adapters |
|------|------|---------|
| 0 | 所有卡分页（E 卡+领货码） | GIFT_CARD |
| 1 / -1 | 可用 / 不可用 E 卡分页 | GIFT_CARD |
| 2 / -2 | 可用 / 不可用领货码分页 | GIFT_CARD |
| 3 / -3 | 可用/不可用 E 卡+沃尔玛卡分页 | GIFT_CARD + BRAND_CARD |
| 4 / -4 | 可用 / 不可用福粒卡分页 | GIFT_CARD |
| 5 / -5 | 可用 / 不可用购物卡分页 | GIFT_CARD |
| 6 / -6 | 可用 / 不可用外卖卡分页 | GIFT_CARD |
| 7 / -7 | 可用 / 不可用品牌饭卡分页 | GIFT_CARD |
| 8 | 品牌饭卡月卡代我充分页 | GIFT_CARD |
| 9 / -9 | 可用 / 不可用大促卡分页（大促 E 卡） | GIFT_CARD |
| 10000 | 所有卡分页（礼品卡+福粒+沃尔玛卡） | GIFT_CARD + BRAND_CARD |

queryType=9/-9（2026-11 新增）：QueryTypeEnum 新增 9（available=1，"所有可用大促卡分页"）与 -9（available=0，"所有不可用大促卡分页"），仍走 E 卡侧 GIFT_CARD 适配器（不新增 adapter）。执行链 QueryGiftCardStrategy 将 9/-9 映射到新增结果枚举 VirtualCardResultEnum.XCARD（"xcard"，"大促 E 卡"），并映射到 GiftQueryTypeEnum 9/-9（"所有可用/不可用大促 E 卡"）传礼品卡侧。BRD 若要"大促卡/E卡分页展示"，现状此前无此 queryType，属真新增能力。[core:代码分析 2026-11] [core:代码分析 QueryTypeEnum.java 38-41; VirtualCardResultEnum.java 20; GiftQueryTypeEnum.java 28-30; QueryGiftCardStrategy.java 375-376,872-875]

配套（域外备注）：结算选卡 SelectGiftCardStrategy 通过 businessEnv.bizTags 含 openXcardFloor 标识别 brandType=1 且 subBrandType=XCARD 的卡——openXcardFloor 消费在选卡侧（settlement 域），本域只记查询/展示侧。[core:代码分析 2026-11] [core:代码分析 SelectGiftCardStrategy.java 1840-1844]

配套（域外备注，2026-11）：结算选卡出参新增 monthlyDirectRechargeResultList（月卡直充结果）与 extMap 透传，属 settlement 域为主，跨域同步时一并核。[core:代码分析 2026-11] [core:代码分析 SelectGiftCardStrategy.java 515]

##### §12 出参扩展（VirtualCardVO 新增展示字段，2026-11）

E 卡分页查询出参 VirtualCardVO 新增字段（AbstractGiftCardStrategy 转换全量透传，新增 transferSubAssetVo/transferSubCardVo 方法）：[core:代码分析 2026-11] [core:代码分析 VirtualCardVO.java 193-276; AbstractGiftCardStrategy.java 326-340,429,502]

| 字段 | 业务含义 |
|------|---------|
| giftSubAssetVo | E 卡红包节点赠金子资产（SubAssetVo） |
| giftSubCardVo | 子卡（VirtualCardSubVO，含 canUseSkus/discountTotal/discountSkus 扁平结构） |
| costBusinessId / costRuleBusinessType | 赠金费用业务标识 / 费用规则业务类型 |
| disableCode | 卡不可用 code（使"不可用原因"可结构化展示） |
| toCDiscountServiceFeeAmount | C 端承担的折扣服务费 |
| discountServiceFeeAmountPayer | 服务费承担方 |
| extMap | 扩展信息透传（字段旧有，转换层 setExtMap 透传为新加） |

SubAssetVo 同步新增 giftCardExtInfo/costBusinessId/costRuleBusinessType。[core:代码分析 2026-11] [core:代码分析 SubAssetVo.java 131-143] VirtualCardDiscountSkuVO 新增 assetType。[core:代码分析 2026-11] [core:代码分析 VirtualCardDiscountSkuVO.java 54] 时尚卡赠金明细匹配增加 memberId 判空防御。[core:代码分析 2026-11] [core:代码分析 QueryGiftCardStrategy.java 442]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#12. E 卡 / 沃尔玛卡分页查询（QueryVirtualCardService）` |
