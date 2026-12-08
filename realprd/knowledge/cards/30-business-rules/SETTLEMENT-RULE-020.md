---
schema_version: 1
id: SETTLEMENT-RULE-020
type: business-rule
title: settlement · 20. 按 sku 查卡：红包白名单配置…
domain: settlement
tags:
- '20.'
- 按
- sku
- 查卡：红包白名单配置源切换与地址透传
- 2026-11
- 主归属
- shop-display
- settlement
summary: 20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display） 本条主归属 shop-display 域（见 core/shop-display.md §18 按 SKU 查适用卡能力），此处仅记与结算查/选卡链相关的口径变化。
  - QueryAllCardsBySkus…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 372
  legacy_end_line: 378
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display）
  conclusion: 20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display） 本条主归属 shop-display 域（见 core/shop-display.md §18 按 SKU
    查适用卡能力），此处仅记与结算查/选卡链相关的口径变化。 - QueryAllCardsBySkus…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 20. 按 sku 查卡：红包白名单配置…

## 定义
20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display） 本条主归属 shop-display 域（见 core/shop-display.md §18 按 SKU 查适用卡能力），此处仅记与结算查/选卡链相关的口径变化。 - QueryAllCardsBySkus…

## 结构
#### 20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display）

> 本条主归属 shop-display 域（见 core/shop-display.md §18 按 SKU 查适用卡能力），此处仅记与结算查/选卡链相关的口径变化。

- QueryAllCardsBySkusStrategy（按 sku 查所有卡）在 FUNCTION_MARK_GET_ALL_SUB_ASSET 场景下，红包机构白名单配置引用由 `selectGiftCardHongBaoOrgStr` 切换为 `queryGiftCardHongBaoOrgStr`，效果=白名单从 "Fashion_Card,Takeout_Card" 变为 "JD_CHAO_SHI,Fashion_Card,Takeout_Card"（新增超市 org）。[core:代码分析 2026-11 QueryAllCardsBySkusStrategy.java L341-343; MetaData.java L429-433]
- OrderProductInfoVo 新增 deliveryAddress/storeAddress（AddressInfoVo：四级行政区 id+详址+经纬度+id），策略内转换为 AddressInfoDto 透传给下游礼品卡服务——是月卡门店波次地址需求的输入链路配套。[core:代码分析 2026-11 OrderProductInfoVo.java L174-181,498-514; AddressInfoVo.java L39-43; QueryAllCardsBySkusStrategy.java L447-461]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display）` |
