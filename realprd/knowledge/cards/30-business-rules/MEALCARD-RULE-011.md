---
schema_version: 1
id: MEALCARD-RULE-011
type: business-rule
title: meal-card · 11. 2026-11 代码同步新增事实
domain: meal-card
tags:
- '11.'
- 2026-11
- 代码同步新增事实
- meal-card
- meal-card:11. 2026-11 代码同步新增事实
summary: 11. 2026-11 代码同步新增事实 本次同步（快照 43de5317c→d64d594a，2026-11-02）的其余新增事实按主题归集；主变更已就地写入 §3.5/§3.7/§5/§6。报告：docs/sync-core-report-2026-11-03.md。
  11.1 充值档位查询入参补传门店/地址维度…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#11. 2026-11 代码同步新增事实
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:11. 2026-11 代码同步新增事实
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 533
  legacy_end_line: 561
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 11. 2026-11 代码同步新增事实
  conclusion: 11. 2026-11 代码同步新增事实 本次同步（快照 43de5317c→d64d594a，2026-11-02）的其余新增事实按主题归集；主变更已就地写入 §3.5/§3.7/§5/§6。报告：docs/sync-core-report-2026-11-03.md。
    11.1 充值档位查询入参补传门店/地址维度…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 11. 2026-11 代码同步新增事实

## 定义
11. 2026-11 代码同步新增事实 本次同步（快照 43de5317c→d64d594a，2026-11-02）的其余新增事实按主题归集；主变更已就地写入 §3.5/§3.7/§5/§6。报告：docs/sync-core-report-2026-11-03.md。 11.1 充值档位查询入参补传门店/地址维度…

## 结构
#### 11. 2026-11 代码同步新增事实

> 本次同步（快照 43de5317c→d64d594a，2026-11-02）的其余新增事实按主题归集；主变更已就地写入 §3.5/§3.7/§5/§6。报告：docs/sync-core-report-2026-11-03.md。

##### 11.1 充值档位查询入参补传门店/地址维度字段（含原转换 bug 修复）

[core:代码分析 CommonRechargeInfoServiceImpl.java:1527-1567（convertProduct）；GiftCardQueryServiceImpl.java:250-308（buildProductParam→buildProductInfoList）、312-326（convertAddressInfo）；commit 9d3c35109/b502084f6；2026-11 代码同步]

推荐链构造激励档位查询入参的商品转换（convertProduct）补齐 deliveryAddress（收货地址）、storeAddress（门店地址）、storeCategoryLevel1Id（门店一级类目）、storeName、vendorName、skuNum、virtualGroupUuidList 等字段。原实现有 bug（storeId 错赋给 storeCategoryLevel1Id、deliveryAddress 自赋值空操作、两参数 TODO 缺失、skuNum 误写为重复 setSkuName）已修复。

入站 RPC 侧 GiftCardQueryServiceImpl 的商品转换同样补齐 deliveryAddress/storeAddress/storeCategoryLevel1Id：删除有同样 bug 的旧 convertProduct，改走共享 buildProductInfoList，新增 convertAddressInfo 转换器。

> 归属说明：该透传主要服务激励档位查询与礼品卡校验链路的门店/地址维度（月卡周菜单门店维度的配套数据通道）；月卡计次本身只用本地 param.products 不经此转换。主归属待上游核对（可能属购物卡/E卡/礼品卡校验模块）。

##### 11.2 档位查询链路行为变更（漏检补充）

[core:代码分析 CommonRechargeInfoServiceImpl.java:1686-1689 + RecommendRechargeBizSceneConfig.java:222；CommonRechargeInfoServiceImpl.java:1694-1698；2026-11 代码同步]

- **并行风控开关** `parallelRechargeRiskControl`（场景配置新开关，默认关）：=true 时给档位查询 ext 追加并行风控功能标，月卡/购物卡档位查询的风控可由串行转并行执行。
- **只查零余额卡功能标** `onlyQueryZeroBalanceCard`（ExpKeyConstants 新常量 ONLY_QUERY_ZERO_BALANCE_CARD_RECHARGE_INFO）：ext 命中时跳过有正余额的 mid 不查档位（订单列表卡推荐场景）。同一 buildRechargeInfoQueryParam 内的查询行为变更。

##### 11.3 归属他域的关联变更（只记指向）

以下变更触达本模块文件但主归属他域，只记影响面与指向，细节见对应模块：

- **XCARD 大促E卡独立楼层**：选卡分组新增，bizTags 含 openXcardFloor 时 brandType=1 且 subBrandType=3 的卡分到新 XCARD 组而非 E 卡组。属 E卡域。[core:代码分析 SelectGiftCardStrategy.java:1840-1845 + VirtualCardResultEnum.java:19；2026-11 代码同步]
- **E卡拆分金额出参**：总优惠 DiscountVo 新增 giftSubAssetDiscountAmount/giftSubCardDiscountAmount 两字段（按 giftSubAssetVo/giftSubCardVo 汇总回填）。属 E卡域。[core:代码分析 DiscountVo.java:179,183 + SelectGiftCardStrategy.java:977-985；2026-11 代码同步]
- **红包组织过滤配置（查卡链路）**：查卡链路红包组织过滤开关从 selectGiftCardHongBaoOrgStr（默认 Fashion_Card,Takeout_Card）改为 queryGiftCardHongBaoOrgStr（默认 JD_CHAO_SHI,Fashion_Card,Takeout_Card，多了超市卡），查卡可见红包范围变化。属选卡链路（红包/查卡）。[core:代码分析 QueryAllCardsBySkusStrategy.java:342-343；2026-11 代码同步]
- **推卡规则新开关一批**：场景配置另新增 crossGroupDedupRuleMapForCardType（跨分堆择一 MIN/MAX）、minGiveAmountMapForCardType（卡类型最小赠金不推）、needQueryCrowdPool（人群池查询）、touchstoneExperimentConfig（试金石实验活动类型过滤），直接影响推卡规则计算与档位过滤的判定输入。主归属推荐/推卡规则（recommendation/recharge）。[core:代码分析 RecommendRechargeBizSceneConfig.java:206,212,215,230；2026-11 代码同步]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#11. 2026-11 代码同步新增事实` |
