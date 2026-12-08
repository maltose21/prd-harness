---
schema_version: 1
id: SHOPDISPLAY-RULE-010
type: business-rule
title: shop-display · 10. 充值档位信息入口（Query…
domain: shop-display
tags:
- '10.'
- 充值档位信息入口
- QueryVirtualCardRechargeInfoService
- shop-display
- shop-display:10. 充值档位信息入口（QueryVirtualCardRechargeInfoService）
summary: 10. 充值档位信息入口（QueryVirtualCardRechargeInfoService） [core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/45-64,
  getRechargeInfoQueryStrategyNameList/16…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#10. 充值档位信息入口（QueryVirtualCardRechargeInfoService）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:10. 充值档位信息入口（QueryVirtualCardRechargeInfoService）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 239
  legacy_end_line: 282
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 10. 充值档位信息入口（QueryVirtualCardRechargeInfoService）
  conclusion: 10. 充值档位信息入口（QueryVirtualCardRechargeInfoService） [core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/45-64,
    getRechargeInfoQueryStrategyNameList/16…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 10. 充值档位信息入口（Query…

## 定义
10. 充值档位信息入口（QueryVirtualCardRechargeInfoService） [core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/45-64, getRechargeInfoQueryStrategyNameList/16…

## 结构
#### 10. 充值档位信息入口（QueryVirtualCardRechargeInfoService）

[core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/45-64, getRechargeInfoQueryStrategyNameList/161-178]
商详卡权益楼层的档位查询入口，按入参列表中每项 type 路由到不同策略：

| 入参 type | 路由策略 |
|----------|---------|
| 3 (购物卡) | giftCard_queryGiftCardRechargeInfoStrategy |
| 4 (月卡) | giftCard_queryMonthlyCardRechargeInfoStrategy |
| 5 (E 卡) | giftCard_queryShoppingRefundGiveStrategy |

- 单策略 → 直接 `getListResult`；多策略 → 线程池并发提交后 `mergeResult` 合并 [core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/55-63]
- **后置两步过滤**（doBusiness 尾部）[core:代码分析 QueryVirtualCardRechargeInfoService.java doBusiness/74-81]：
  - `applyRechargePriceFilterByCalVersion`：extMap 带 calVersion 时按 `RechargeInfoCalculateMethodHelper.calculateRechargeMethodVersionMap` 过滤档位，过滤后为空则移除该活动。**可用计算版本目标快照扩到 V26**：V19（超市卡商详可再享楼层）、V21（E卡简化版）、V22（图书卡动态档）、V23（健康卡）、V24（超市卡 V14 变体）沿用既有规则；V20 迁出为独立 Spring bean EcardJmjyV20Service 不入注册表。2026-12 新增 V25（保留正赠金或 type=3 算法档，保持原顺序和金额，算法档赠金 null/0/负数也保留）与 V26（月卡升档选档，候选/第二小比例/双守门详见 recommendation 域，候选集为空返回空）。过滤逻辑本身未变，可用版本号集合扩大；静态注册不证明运行场景已配置 V25/V26。[core:代码分析 2026-12 RechargeInfoCalculateMethodHelper.java:161-167,570-579,1237-1515; QueryVirtualCardRechargeInfoService.java 75,81，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
  - `fillRechargeUrlForPriceInfos`：extMap 带 needRechargeUrl 时按 subType 从 `metaData.defaultShoppingCardRechargeUrlConfigMap` 拼充值链接
- 合并结果码：全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；全 SYSTEM_DEGRADATION→SYSTEM_DEGRADATION；否则 INCOMPLETE [core:代码分析 QueryVirtualCardRechargeInfoService.java mergeResult/115-122]
- **推档位/上浮/验资等档位计算细节属 recommendation 域（CardRightRechargeInfoStrategy），本域只负责入口路由与结果合并，不展开。详见 recommendation 域。**

##### §10 档位出参扩展（2026-11 新增，老购物卡链路与 vendor 链路共用 DTO→VO 转换 CardRechargeInfoConvertHelper）

档位出参 RechargePriceInfo 新增 5 字段：[core:代码分析 2026-11] [core:代码分析 RechargePriceInfo.java 152-164; CardRechargeInfoConvertHelper.java 99-103]

| 字段 | 含义 |
|------|------|
| rechargeUpliftRatio | 本金上浮比例（百分数，动态档位必需） |
| realNameStrategy | 实名策略：0/null 不限制、1 已实名、2 明确未实名 |
| strategyId | 档位实验策略值（非空白时须与活动 touchstoneParamValue 精确相等） |
| tierCustomerType | 人群档位类型（仅值 13 要求本次请求命中 tierCrowdPoolId 人群池） |
| tierCrowdPoolId | 人群池 ID |

活动级 RechargeInfoVo 新增 touchstoneParamValue（所属活动的试金石命中值，RPC 层从激励活动透传，旧活动可为空）。[core:代码分析 2026-11] [core:代码分析 RechargeInfoVo.java 153; MyGiftCardServiceRpcImpl.java 204,237; CardRechargeInfoConvertHelper.java 55]

新增档位类型常量 DYNAMIC_FIXED_AMOUNT_GIFT_TYPE=4（算法查询准入、固定金额推荐档位）：queryGiftCardRechargeInfoV2 带 needQueryAlgorithmRechargeInfo 时档位类型请求集从 {1,2,3} 扩为 {1,2,3,4}；不传 needQueryAlgorithmRechargeInfo 时仍不设置类型集合（默认返回 1/2）。[core:代码分析 2026-11] [core:代码分析 Constants.java 258; MyGiftCardServiceRpcImpl.java 397-400,419-421]

人群池匹配判定在推荐链路（recommendation 域）实现，本域只记展示出参透传；配置源为 DUCC shoppingCardRechargeCrowdPoolMap（人群池映射）。[core:代码分析 2026-11] [core:代码分析 MetaData.java 430-432]

**E 卡档位策略分工重构（2026-11，jmjy2 v4）**：§10 type=5 路由的 E 卡档位策略 QueryGiftCardPromotionInfoStrategy（bean=giftCard_queryShoppingRefundGiveStrategy，queryShoppingRefundGive）不再发 RPC/不做匹配决策——promotion 下发的全部 rule（新老用户/实验）都组装成档位，userType/experimentId/experimentGroupId/frequencyPeriod/frequencyCount/historyOrderNo/upGiveRate 等决策字段透传进档位 extMap，决策改由 V20 算法完成；batchValidUser 固定追加 historyOrderNo=1-4 四条查询。影响"现状 E 卡档位查询返回什么/过滤谁决定"的判断：档位过滤决策从策略层移入 V20 算法层。[core:代码分析 2026-11] [core:代码分析 QueryGiftCardPromotionInfoStrategy.java 52-58,164-185]

**2026-11 新增 DUCC 配置（§10/§17.3 链路配套）**：ecard_jmjy_uplift_multiselect_enable（默认 true，E 卡即买即用上浮多选开关）、shoppingCardRechargeCrowdPoolMap（人群池映射，tierCustomerType=13 判定的配置源，直接参与"档位是否命中人群"的现状判定）、uservo.frequency.tag.key（频次标签 key，默认 2241935）。[core:代码分析 2026-11] [core:代码分析 MetaData.java 276,430-432,568]

**extMap 功能标提示（2026-11）**：新增功能标 defaultSelectMonthlyStepWhenCoverFee——可一单回本时忽略 DUCC 开关主动全量勾选月卡充值档位（主属 recharge/结算域，但同一 RechargeInfoGroupQueryParam extMap 体系，做 §10 档位查询需求时需知晓）。[core:代码分析 2026-11] [core:代码分析 ExpKeyConstants.java 249; MonthlyCardHelper.java 38-59]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#10. 充值档位信息入口（QueryVirtualCardRechargeInfoService）` |
