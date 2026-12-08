---
schema_version: 1
id: SHOPDISPLAY-RULE-017
type: business-rule
title: shop-display · 18. 按 SKU 查适用卡能力（Q…
domain: shop-display
tags:
- '18.'
- 按
- SKU
- 查适用卡能力
- QueryAllVirtualCardsBySkusService
- QueryAllCardsBySkusStrategy
- shop-display
- shop-display:18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy）
summary: 18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy） 给定商品 SKU + pin，查该用户可用于这些 SKU 的全部适用卡（含赠金余额）。区别于
  §3 按卡 ID 查、§13 资产汇总、§17 按商家查——…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 507
  legacy_end_line: 518
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy）
  conclusion: 18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy） 给定商品 SKU + pin，查该用户可用于这些 SKU
    的全部适用卡（含赠金余额）。区别于 §3 按卡 ID 查、§13 资产汇总、§17 按商家查——…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 18. 按 SKU 查适用卡能力（Q…

## 定义
18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy） 给定商品 SKU + pin，查该用户可用于这些 SKU 的全部适用卡（含赠金余额）。区别于 §3 按卡 ID 查、§13 资产汇总、§17 按商家查——…

## 结构
#### 18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy）

> 给定商品 SKU + pin，查该用户可用于这些 SKU 的全部适用卡（含赠金余额）。区别于 §3 按卡 ID 查、§13 资产汇总、§17 按商家查——本能力以 **SKU 维度**匹配适用卡。

- JSF：`VirtualCardQueryService.queryAllVirtualCardsBySkus(QuerySkuVirtualCardParam)` → `Result<CardQueryResultVo>` [core:代码分析 QueryAllVirtualCardsBySkusService.java][core:代码分析 QueryAllCardsBySkusStrategy.java doBusiness/80]
- 入参 `QuerySkuVirtualCardParam`：pin、businessEnvVO、cardTypeParamVoList、orderProductInfoVoList、uniformBizInfo。降级门 `!isQueryAllVirtualCardSwitch()`。
- **并行查两路**：(a) 适用卡 `giftCardQueryServiceRpc.queryAllCardsBySkus`；(b) 实名校验 `validateRealName`（needRealNameVerify 且 eid 非空时才查）。
- **赠金合并**：开关 `isQueryAllVirtualCardWithHongBaoSwitch` 开且红包体系 org 非空 → `getUsableHongBaoListForDSJ`，按 mid 合并进 CardSuitBalance（zjBalance/balance）。**2026-11 变更（全量子资产场景）**：remarkMap 带 FUNCTION_MARK_GET_ALL_SUB_ASSET 时，红包体系列表改读 `metaData.getQueryGiftCardHongBaoOrgStr()`（默认 "JD_CHAO_SHI,Fashion_Card,Takeout_Card"），原来读 `getSelectGiftCardHongBaoOrgStr()`（默认 "Fashion_Card,Takeout_Card"，该 key 仍存在，非删除）——即超市卡红包体系进入该链路的合并范围，全量子资产场景下超市卡赠金开始并入。[core:代码分析 2026-11] [core:代码分析 QueryAllCardsBySkusStrategy.java 341-343]
- **入参地址维度（2026-11 新增）**：OrderProductInfoVo 新增 deliveryAddress（订单配送地址）与 storeAddress（店铺地址）两字段（AddressInfoVo：province/city/county/town 四级 id + addressDetail + 经纬度），Strategy→RPC DTO 与 GiftCardQueryServiceImpl SOA 出口双向转换透传。此前地址不参与 SKU 匹配入参；BRD 要"按地址/门店维度匹配适用卡"属真新增。[core:代码分析 2026-11] [core:代码分析 OrderProductInfoVo.java 177-181; AddressInfoVo.java 13-37; QueryAllCardsBySkusStrategy.java 447-448,452; GiftCardQueryServiceImpl.java 297-298,312]
- **出参店铺一级类目（2026-11 新增）**：SOA 出口商品信息新增 storeCategoryLevel1Id（店铺一级类目）透传，SKU 适用卡匹配多了一个类目维度。[core:代码分析 2026-11] [core:代码分析 GiftCardQueryServiceImpl.java 296]
- **doFilter 屏蔽信用充值的品牌饭卡**：subType=1089（外卖品牌卡）且 subMemberBusinessType 为 CREDIT(1)/MONTHLY_CREDIT(2) 时屏蔽，除非 remarkMap 标 cancelBlockCreditMealBrand。
- **请求级 extMap 端到端透传（2026-12 变更）**：`CardQueryResultDTO` 新增 `Map<String,String> extMap`；`GiftCardQueryServiceImpl` 从下游 `CardQueryResult` 拷贝，`QueryAllCardsBySkusStrategy` 再 `putAll` 到 `CardQueryResultVo.extMap`。若下游 extMap 含 `subMsg` 同 key，会在既有 subMsg 写入后覆盖该 key；具体扩展 key 的业务含义需下游契约另证。[core:代码分析 2026-12 CardQueryResultDTO.java:20、GiftCardQueryServiceImpl.java:127-134、QueryAllCardsBySkusStrategy.java:264-271，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#18. 按 SKU 查适用卡能力（QueryAllVirtualCardsBySkusService / QueryAllCardsBySkusStrategy）` |
