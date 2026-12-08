---
schema_version: 1
id: SETTLEMENT-RULE-016
type: business-rule
title: settlement · 16. E 卡拆分子资产/子卡金额透传（…
domain: settlement
tags:
- '16.'
- E
- 卡拆分子资产
- 子卡金额透传
- 2026-11
- 新增
- settlement
- settlement:16. E 卡拆分子资产/子卡金额透传（2026-11 新增）
summary: 16. E 卡拆分子资产/子卡金额透传（2026-11 新增） - 卡级出参 ：VirtualCardVO 新增 giftSubAssetVo （SubAssetVo，"E 卡拆分出来的 E 卡红包节点"）与 giftSubCardVo
  （VirtualCardSubVO：canUseSkus/discountTot…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#16. E 卡拆分子资产/子卡金额透传（2026-11 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:16. E 卡拆分子资产/子卡金额透传（2026-11 新增）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 351
  legacy_end_line: 356
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 16. E 卡拆分子资产/子卡金额透传（2026-11 新增）
  conclusion: 16. E 卡拆分子资产/子卡金额透传（2026-11 新增） - 卡级出参 ：VirtualCardVO 新增 giftSubAssetVo （SubAssetVo，"E 卡拆分出来的 E 卡红包节点"）与 giftSubCardVo
    （VirtualCardSubVO：canUseSkus/discountTot…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 16. E 卡拆分子资产/子卡金额透传（…

## 定义
16. E 卡拆分子资产/子卡金额透传（2026-11 新增） - 卡级出参 ：VirtualCardVO 新增 giftSubAssetVo （SubAssetVo，"E 卡拆分出来的 E 卡红包节点"）与 giftSubCardVo （VirtualCardSubVO：canUseSkus/discountTot…

## 结构
#### 16. E 卡拆分子资产/子卡金额透传（2026-11 新增）

- **卡级出参**：VirtualCardVO 新增 `giftSubAssetVo`（SubAssetVo，"E 卡拆分出来的 E 卡红包节点"）与 `giftSubCardVo`（VirtualCardSubVO：canUseSkus/discountTotal/discountSkus，"E 卡拆分出来的 E 卡金额"）；AbstractGiftCardStrategy 从礼品卡下游结果一一透传（含 costBusinessId/costRuleBusinessType/disableCode/extMap）。[core:代码分析 2026-11 VirtualCardVO.java L259-276; VirtualCardSubVO.java L15-30; AbstractGiftCardStrategy.java L335-341,429-502]
- **折扣汇总**：DiscountVo 新增 giftSubAssetDiscountAmount/giftSubCardDiscountAmount；选卡策略按勾选卡累加（giftSubAssetVo.discountCurrentUsed 与 giftSubCardVo.discountTotal），SelectVirtualCardService 再做楼层级汇总（VirtualCardResultVO.giftSubAssetDiscountAmount/giftSubCardDiscountAmount，仅 cardCheckType=true 累加）。[core:代码分析 2026-11 DiscountVo.java L177-183; SelectGiftCardStrategy.java L976-986,1213-1214; SelectVirtualCardService.java L167-185]
- **配套字段**：SubAssetVo 新增 giftCardExtInfo/costBusinessId/costRuleBusinessType；VirtualCardDiscountSkuVO 新增 assetType（资产抵扣类型），均同步透传。[core:代码分析 2026-11 SubAssetVo.java L131-143; VirtualCardDiscountSkuVO.java L50-53]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#16. E 卡拆分子资产/子卡金额透传（2026-11 新增）` |
