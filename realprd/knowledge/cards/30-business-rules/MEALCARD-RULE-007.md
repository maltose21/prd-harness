---
schema_version: 1
id: MEALCARD-RULE-007
type: business-rule
title: meal-card · 6. 月卡推荐结果出参结构
domain: meal-card
tags:
- '6.'
- 月卡推荐结果出参结构
- meal-card
- meal-card:6. 月卡推荐结果出参结构
summary: 6. 月卡推荐结果出参结构 [core:代码分析 MonthlyCardRecommendVo.java 行9-89] — 推荐接口出参挂载的月卡推荐对象： 字段 含义 ------ ------ monthlyCardAccount
  月卡账户信息（见下） monthlyCardCanUseForCreditRech…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#6. 月卡推荐结果出参结构
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:6. 月卡推荐结果出参结构
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 407
  legacy_end_line: 455
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 6. 月卡推荐结果出参结构
  conclusion: 6. 月卡推荐结果出参结构 [core:代码分析 MonthlyCardRecommendVo.java 行9-89] — 推荐接口出参挂载的月卡推荐对象： 字段 含义 ------ ------ monthlyCardAccount
    月卡账户信息（见下） monthlyCardCanUseForCreditRech…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 6. 月卡推荐结果出参结构

## 定义
6. 月卡推荐结果出参结构 [core:代码分析 MonthlyCardRecommendVo.java 行9-89] — 推荐接口出参挂载的月卡推荐对象： 字段 含义 ------ ------ monthlyCardAccount 月卡账户信息（见下） monthlyCardCanUseForCreditRech…

## 结构
#### 6. 月卡推荐结果出参结构

[core:代码分析 MonthlyCardRecommendVo.java 行9-89] — 推荐接口出参挂载的月卡推荐对象：

| 字段 | 含义 |
|------|------|
| monthlyCardAccount | 月卡账户信息（见下） |
| monthlyCardCanUseForCreditRechargeCardVoList | 本单可用的"月卡权益用于信用充值卡"列表（用余额抵扣部分） |
| recommendMonthlyCardRechargeVo | 本单推荐的月卡权益即买即用信息 |
| recommendMonthlyCardCanUseForCreditRechargeCardVoList | 推荐充值后可用的月卡信用充值卡列表 |
| unUsedMonthlyCardInfo | 未使用的月卡信息（计算口径见 §6 fillUnUsedMonthlyCardInfo 说明，2026-11 起两出参互斥） |
| unUsedRecommendMonthlyCardInfo | 推荐的未使用月卡信息（同上，余额侧有剩余时不再同时下发） |

[core:代码分析 MonthlyCardRechargeRecommendVo.java 快照d64d594a]（recommendMonthlyCardRechargeVo 展开）：`needMonthlyCardRecharge`(是否需即买即用充值)、`rechargeInfoVoList`(即买即用档位=monthlyRechargeInfoVos)、`rechargeAndUseMonthlyCardAmount`(即买即用次数，取值口径 2026-11 变更，见下)、`rechargeAndUseGiftAmount`(赠金总抵扣)、**`giftAmountCanCoverRechargeFee`（月卡即买即用后赠金总抵扣是否覆盖充值费="一单回本"标识，端上展示关键）**。

**rechargeAndUseMonthlyCardAmount（即买即用次数）取值口径（2026-11 变更）** [core:代码分析 RechargeHelper.java:1971-1980；SelectGiftCardStrategy.java:706,742；commit d50f26307/043b383e4；2026-11 代码同步]：从"即买即用 mid 集合张数(size)"改为 `max(0, Σ余额集mid单元数 + Σ即买即用集mid单元数 − 账户可用次数)`，下限0；代码注释明确不用计次 totalCount（那是全部命中卡候选态总数，背包淘汰部分 mid 时会偏大）。试算侧月卡即买即用结果同口径 `max(0, totalCount − 账户余量)`。VENDER 模式下 usageByMid 每 mid=1，等价于原 mid 张数差，老口径零回归。

**unUsedMonthlyCardInfo / unUsedRecommendMonthlyCardInfo 计算口径（2026-11 变更）** [core:代码分析 RechargeHelper.java:1995,2010-2070；FillUnUsedMonthlyCardInfoTest.java:1-50；commit 626ff7620；2026-11 代码同步]：原两个独立方法（buildUnUsedMonthlyCardInfo/buildUnUsedRecommendMonthlyCardInfo，按 mid 张数算）合并为一次回填 `fillUnUsedMonthlyCardInfo`，按单元数严格顺序消耗：
- `totalConsumed` = Σ余额集单元数 + Σ即买即用集单元数（usageByMid 缺 mid 按1计）；
- **余额侧剩余** = `max(0, 账户余量−totalConsumed)`，>0 才返回；`recentlyExpiredTime` 取过期池第 usedByBalance 个元素。**余额侧分支命中后直接 return：余额侧有剩余时充值侧 unUsedRecommendMonthlyCardInfo 不再同时下发（两出参实际互斥；旧两独立方法可各返回一份）**。[core:代码分析 RechargeHelper.java:2030-2038；2026-11 代码同步]
- **充值侧剩余** = `max(0, 首档rechargeLimit−max(0,totalConsumed−账户余量))`，需存在即买即用可用 mid 且>0 才返回；过期时间取充值池第1个。
- 月卡账户为 null 视为余量 0（原直接不返回余额侧，现充值侧仍可能返回）。

[core:代码分析 UnUsedMonthlyCardInfo.java 快照43de5317c]（unUsedMonthlyCardInfo 展开）：`unUsableMonthlyCardAmount`(未使用/不可用月卡张数)、`recentlyExpiredTime`(最近过期时间)。计算算法见上方「unUsedMonthlyCardInfo / unUsedRecommendMonthlyCardInfo 计算口径（2026-11 变更）」。

**DiscountVo.monthlyUsedDetailMap（2026-11 新增出参）**：月卡计次明细下发字段，仅 STORE_WAVE_ADDR 模式下发 4 个固定 key（monthlyUsedTotalCount/monthlyUsedCountByMid/monthlyUsedCountByUnit/monthlyCalcDimensionMode），VENDER 模式返回 null。详见 §3.7.2。[core:代码分析 DiscountVo.java:157-183；2026-11 代码同步]

[core:代码分析 MonthlyCardAccount.java 行9-62]
| 字段 | 含义 |
|------|------|
| accountNo | 月卡账户唯一标识 |
| availableMonthlyCardBalance | 月卡账户当前可用**次数** |
| monthlyCardDiscountAmount | 享受的优惠/折扣金额 |
| monthlyCardSubAccountList | 子账户列表 |

[core:代码分析 MonthlyCardSubAccount.java 行10-47]：`accountNo`、`availableBalance`(可用次数)、`expireDate`(过期日期)

[core:代码分析 MonthlyCardUseVo.java 行10-60]（月卡使用回传）：`useAmount`(使用张数)、`rechargeAmount`(充值张数)、`rechargeAndUseAmount`(充值并使用张数)、`extMap`

[core:代码分析 MonthlyCardCanUseForCreditRechargeCardVo.java 行11-114]（月卡可用于信用充的卡）：`creditRechargeCardVo`(信用充卡余额)、`relatedCardSuitBalanceVos`(关联卡余额)、`creditRechargeCardRechargeInfoVo`(信用充活动)、`canUseSkuUuidSet`(可用商品UUID集)、`monthlyCreditRechargeAmount`(本金)、`monthlyCreditRechargeGiftAmount`(赠金)、`expireDate`、`estimateDiscount`(预估优惠)

[core:代码分析 MonthlyCardRecommendCheckVo.java 行10-49]（提单校验入参）：`monthlyCardForCreditRechargeCardSelectVos`(剩余次数可抵扣部分)、`recommendMonthlyCardForCreditRechargeCardSelectInfos`(推荐充值后可抵扣部分)、`monthlyRechargeStepInfoVos`(月卡权益包即买即用)

[core:代码分析 MonthlyCardForCreditRechargeCardSelectVo.java 行13-50]：`selectedCardInfo`(选中的月卡代充卡)、`relatedCardInfoList`(关联卡)、`rechargeStepInfoVo`(余额不足时选中的充值档位)

[core:代码分析 MonthlyRechargeStepInfoVo.java 行10-130]（月卡即买即用档位，注释明确月卡场景语义）：`type`、`subType`、`rechargePriceId`(月卡场景:唯一id)、`rechargeAmount`(月卡场景:月卡权益包价格)、`skuId`、`rechargeLimit`(月卡场景:券包数量)、`validityPeriodDays`(有效期天数)、`originalPrice`、`extMap`

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#6. 月卡推荐结果出参结构` |
