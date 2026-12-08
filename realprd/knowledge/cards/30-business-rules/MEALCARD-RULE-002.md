---
schema_version: 1
id: MEALCARD-RULE-002
type: business-rule
title: meal-card · 1. 外卖卡对外 RPC 接口（MealC…
domain: meal-card
tags:
- '1.'
- 外卖卡对外
- RPC
- 接口
- MealCardServiceRpcImpl
- meal-card
- meal-card:1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl）
summary: 1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl） [core:代码分析 IMealCardSoaService.java 行18-33 / MealCardServiceRpcImpl.java
  行37-114] MealCardServiceRpcImpl implements IMe…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl）
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 47
  legacy_end_line: 95
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl）
  conclusion: 1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl） [core:代码分析 IMealCardSoaService.java 行18-33 / MealCardServiceRpcImpl.java
    行37-114] MealCardServiceRpcImpl implements IMe…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 1. 外卖卡对外 RPC 接口（MealC…

## 定义
1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl） [core:代码分析 IMealCardSoaService.java 行18-33 / MealCardServiceRpcImpl.java 行37-114] MealCardServiceRpcImpl implements IMe…

## 结构
#### 1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl）

[core:代码分析 IMealCardSoaService.java 行18-33 / MealCardServiceRpcImpl.java 行37-114]

`MealCardServiceRpcImpl implements IMealCardSoaService`，常量 `SYSTEM_NAME = "virtual-card-sdk"`，底层依赖外部 SOA `MealCardBizJsfService`（饭卡/月卡系统）。仅 2 个方法：

##### 1.1 batchQueryCreditRechargeFee — 批量查询信用充值费用

[core:代码分析 MealCardServiceRpcImpl.java batchQueryCreditRechargeFee 行51-85]

- 入参：`List<CreditRechargeFeeQueryDTO>` + `IUserInfoDTO`
- 出参：`ResultDTO<List<CreditRechargeFeeRespDTO>>`
- 下游：`MealCardBizJsfService.batchQueryCreditRechargeFee(CreditRechargeFeeReq)`
- 逻辑：
  1. 构造 `CreditRechargeFeeReq`，`systemName="virtual-card-sdk"`，转换查询条件列表（行56-57）
  2. 当 `userInfoDTO` 非空时，构造 `CreditRechargeDefaultSelectVO`：userPin、scoreMemberLevel、tags、flagInfo，`needDefaultSelectCreditRechargeFlag` 取自 `userInfoDTO.extendMap` 的 `NEED_DEFAULT_SELECT_CREDIT_RECHARGE_FLAG`（缺省 false）（行58-65）→ 用于让下游返回默认勾选的信用充档位
  3. 下游返回 `!checkFail()` 且 data 非空 → 转换为 `CreditRechargeFeeRespDTO` 列表（行74-77）
  4. 异常：catch `Throwable` → 返回 `ErrorCodeEnum.SYSTEM_RPC`（行80-83）

入参字段 [core:代码分析 CreditRechargeFeeQueryDTO.java 行18-24]：`id`、`rechargeAmount`、`giftAmount`、`vendorId`、`venderAttribute`

出参字段 [core:代码分析 CreditRechargeFeeRespDTO.java 行13-22]：`id`、`rechargeAmount`、`giftAmount`、`discount`、`supportCreditRecharge`(是否支持信用充)、`fee`(费用)、`extMap`、`defaultSelectCreditRecharge`(是否默认勾选信用充)

##### 1.2 queryMonthlyCardRules — 查询月卡规则

[core:代码分析 MealCardServiceRpcImpl.java queryMonthlyCardRules 行88-113]

- 入参：`MonthlyCardRulesReqDTO`
- 出参：`ResultDTO<MonthlyCardRulesRespDTO>`
- 下游：`MealCardBizJsfService.queryMonthlyCardRules(MonthlyCardRulesReq)`
- 逻辑：
  1. 转换请求，`systemName="virtual-card-sdk"`，**`queryType=1`（固定，只查月卡规则明细信息）**，透传 `extMap`（行91-95）
  2. 下游返回 `!checkFail()` → 转换为 `MonthlyCardRulesRespDTO`（行103-105）
  3. 异常：catch `Throwable` → `ErrorCodeEnum.SYSTEM_RPC`（行108-111）

入参字段 [core:代码分析 MonthlyCardRulesReqDTO.java 行13-26]：`pin`、`flagInfo`、`scoreMemberLevel`、`provinceId`/`cityId`/`countyId`/`townId`（四级地址）、`subType`、`extMap`、`tags`、`userLevel`、`functionShieldLabel`(功能屏蔽标，如屏蔽券查询)

出参结构 [core:代码分析 MonthlyCardRulesRespDTO.java 行15-19]：`showMonthlyCard`(是否展示月卡)、`extMap`、`monthlyCardRulesVoList`(List)

单条规则 [core:代码分析 MonthlyCardRulesDTO.java 行12-24]：`uuid`(规则唯一id)、`monthlyCardSkuId`、`monthlyCardPrice`(月卡价格)、`monthlyCardOriginalPrice`(原价)、`estimatedSaveAmount`(预计省)、`couponMaxDiscount`(券最大优惠)、`couponNum`(券包数量)、`validityPeriodDays`(有效期天数)、`monthlyCardImg`(月卡图)、`couponVOList`(券列表)

月卡券 [core:代码分析 MonthlyCardCouponDTO.java 行18-35]：`name`、`value`、`otherL`、`batchId`、`num`、`couponStyle`(3=折扣券/0=满减券/54=类满减券)、`benefitTip`、`batchIdList`、`extMap`

> 外卖卡 RPC 层只提供"信用充费用查询"和"月卡规则查询"两类只读能力；普通充值/送礼/周期/转赠的下单履约不在该 RPC，而是通过充值活动类型(§2)走礼品卡下单与激励档位查询链路。

**JSF Consumer 配置** [core:代码分析 spring-config-jsf.xml 行764 mealCardBizJsfService]：alias=`${meal.card.jsf.alias}`(jsf_alias.properties: meal_card_dev)、**timeout=1000ms、retries=0(不重试)、serialization=hessian**。即上面两个只读 RPC 的下游调用超时 1 秒、失败不重试。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#1. 外卖卡对外 RPC 接口（MealCardServiceRpcImpl）` |
