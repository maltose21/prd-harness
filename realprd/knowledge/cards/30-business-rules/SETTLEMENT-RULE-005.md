---
schema_version: 1
id: SETTLEMENT-RULE-005
type: business-rule
title: settlement · 4. 单卡核销主流程（UseGiftCa…
domain: settlement
tags:
- '4.'
- 单卡核销主流程
- UseGiftCardStrategy
- settlement
- settlement:4. 单卡核销主流程（UseGiftCardStrategy）
summary: 4. 单卡核销主流程（UseGiftCardStrategy） 单卡核销远比批量复杂，区分渠道与本金/赠金组合， 并行调用多个下游 。 4.1 渠道分支 - 一号店渠道 （ originId==9 ， ORIGIN YHD ）：走
  doSubmitOrderNewYHD ，单独路径。[core:代码分析 UseGif…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#4. 单卡核销主流程（UseGiftCardStrategy）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:4. 单卡核销主流程（UseGiftCardStrategy）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 109
  legacy_end_line: 161
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 单卡核销主流程（UseGiftCardStrategy）
  conclusion: 4. 单卡核销主流程（UseGiftCardStrategy） 单卡核销远比批量复杂，区分渠道与本金/赠金组合， 并行调用多个下游 。 4.1 渠道分支 - 一号店渠道 （ originId==9 ， ORIGIN
    YHD ）：走 doSubmitOrderNewYHD ，单独路径。[core:代码分析 UseGif…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 4. 单卡核销主流程（UseGiftCa…

## 定义
4. 单卡核销主流程（UseGiftCardStrategy） 单卡核销远比批量复杂，区分渠道与本金/赠金组合， 并行调用多个下游 。 4.1 渠道分支 - 一号店渠道 （ originId==9 ， ORIGIN YHD ）：走 doSubmitOrderNewYHD ，单独路径。[core:代码分析 UseGif…

## 结构
#### 4. 单卡核销主流程（UseGiftCardStrategy）

单卡核销远比批量复杂，区分渠道与本金/赠金组合，**并行调用多个下游**。

##### 4.1 渠道分支
- **一号店渠道**（`originId==9`，`ORIGIN_YHD`）：走 `doSubmitOrderNewYHD`，单独路径。[core:代码分析 UseGiftCardStrategy.java L142-160; Constants.java ORIGIN_YHD=9]
- **非一号店**：按本金/赠金组合分支（见 4.2）。

##### 4.2 本金/赠金组合分支（核心）
判定：`containsCard`= totalAmount>0；`containsSubAsset`= extMap 带使用购物卡标(`SHOPPING_CARD_SUB_ASSET_KEY=1`)且 subAssetTotalAmountForOrder>0；`containsRechargeStep`= rechargeStepInfoVos 非空。[core L274-297]

| 组合 | 处理 | 方法 |
|------|------|------|
| 本金+赠金（或含即买即用档位） | **并行核销** | `asyncUseCardAndSubAsset` |
| 仅本金 | 同步提交混合订单 | `doGiftCardSubmitOrder` → `doSubmitMix` |
| 仅赠金 | 红包使用 + 即买即用发放并用 | `useHongBao` + `hbSendUse` |
| 无本金无赠金 | 直接失败 `buildFailure("无赠金、无本金")` | — |

[core:代码分析 UseGiftCardStrategy.java doBusiness L161-212]

##### 4.3 并行核销（asyncUseCardAndSubAsset）
通过 `jsfTaskExecutor` 线程池并行提交，线程超时 `THREAD_TIMEOUT=1000ms`：[core L305-381, L110]

> `jsfTaskExecutor` 线程池配置（bean `spring-config-thread.xml`，核销/回滚并行共用）：core=32、max=256、**queue=0**、拒绝策略 **CallerRunsPolicy**（队满交主线程执行）、keepAlive=300s。queue=0+CallerRuns 意味着并发打满时核销请求在调用线程同步跑、不排队。[core:代码分析 spring-config-thread.xml jsfTaskExecutor]
1. 普通红包赠金使用 `getHongBaoUseResult` → `hongBaoTradeService.useHongBao`
2. 礼品卡促销 token 预占 `myGiftCardServiceRpc.consumePromotionToken`
3. 卡本金提单 `doGiftCardSubmitOrder` → `doSubmitMix`（**本金无论是否使用都调用，携带赠金信息做校验**）
4. 月卡资产消费（按需）`doAssetAccountConsume`
5. 即买即用红包发放并使用 `hbSendUse` → `hongBaoSendService.batchSendHongBao`

**成功判定（全部成功才算成功）**：`serviceResult.isFlag() && hongBaoUseResult.isSuccess() && batchSendResult.isSuccess() && assetResult.isSuccess() && promotionCheckResult.isSuccess()`。任一失败即 `buildFailure`，按 本金→普通赠金→发放赠金→月卡资产→促销token 顺序取第一个失败码。[core L361-376]

##### 4.4 赠金分堆（关键概念）
赠金按红包状态分两堆：状态 `HONG_BAO_STATE_FROZEN=5`(冻结) → `SPECIAL_HONGBAO`(即买即用虚拟红包/特殊红包)，否则 → `NORMAL_HONGBAO`(普通红包)。普通红包走 `useHongBao` 核销；特殊红包走 `batchSendHongBao` 发放并使用。[core L628-654; Constants.java HONG_BAO_STATE_FROZEN=5, NORMAL_HONGBAO/SPECIAL_HONGBAO]

##### 4.5 月卡资产消费
含月卡且 useAmount>0 时调用资产账户服务：即买即用走 `accChargeConsume`（带冻结金额/过期时间），非即买即用走 `accConsume`；折扣金额=所选月卡 subAssetTotalDiscountAmount 求和×100。[core:代码分析 UseGiftCardStrategy.java doAssetAccountConsume L461-496]

##### 4.6 选卡链月卡计次口径（2026-11 新增，双口径灰度可切）

> 主归属为 meal-card 域；因 `SelectGiftCardStrategy` 是结算选卡链路本体，本节记录选卡链侧事实。推荐链侧（月卡代我充）见 core/meal-card.md；机制全文（配置/维度完整性/回退）见 core/meal-card.md 与 core/recharge.md。

- **计次入口**：选卡链 `SelectGiftCardStrategy` 调用 `MonthlyCardUsageCalculator` 计算月卡使用次数；月卡代我充推荐链（`CommonRechargeInfoServiceImpl`）同样调用——**选卡链与推荐链双入口**，新口径覆盖两条链。[core:代码分析 2026-11 SelectGiftCardStrategy.java L617-619; CommonRechargeInfoServiceImpl.java L3012-3027]
- **新口径 STORE_WAVE_ADDR（门店×配送波次×地址）**：灰度开关为 DUCC 配置 `monthlyUsageStoreWaveAddrCalcConfig`（globalEnable=true 直接生效；否则 businessEnv.bizTags 命中白名单 bizTagSet 任一生效；配置类默认空对象即灰度默认关闭）。命中且维度完整时：unitKey={memberId}_{storeId}_{deliveryWave}_{地址键}，**地址键优先取 AddressInfoVo.id，无 id 时取 MD5(provinceId|cityId|countyId|townId|addressDetail) 五段拼接的前 16 位 hex**，totalCount=去重 unitKey 数。[core:代码分析 2026-11 MonthlyCardUsageCalculator.java L60-68,75-96,113-133,137-180,183-209]
- **维度完整性 strict 校验**：每张命中月卡的每个命中商品须 storeId/deliveryWave/addressDetail 非空且四级行政区 id（provinceId/cityId/countyId/townId）非 null（townId=0 合法），任一缺失整单回退老口径。[core:代码分析 2026-11 MonthlyCardUsageCalculator.java L113-133]
- **回退与容错**：未命中灰度/维度不全/任何异常 → 回退 VENDER 老口径（每 mid 记 1 次、totalCount=mid 数），不抛主链。[core:代码分析 2026-11 MonthlyCardUsageCalculator.java L137-180]
- **即买即用数量联动（口径变化）**：月卡即买即用数量的 monthlyUsed 从"勾选张数 collect.size()"改为"计次 totalCount"；即买即用张数（monthlyUsed - monthlyBalanceAmount）计算加 `Math.max(0L,·)` 防负。[core:代码分析 2026-11 SelectGiftCardStrategy.java L705,742]
- **明细出参**：DiscountVo 新增 monthlyUsedDetailMap，仅 STORE_WAVE_ADDR 模式下发 4 个固定 key（monthlyUsedTotalCount/monthlyUsedCountByMid/monthlyUsedCountByUnit/monthlyCalcDimensionMode），VENDER 模式为 null（区分"没算"与"算了但为空"）。[core:代码分析 2026-11 DiscountVo.java L163-175; MonthlyCardUsageResult.java L44-58; MonthlyUsedDetailKey.java L19-36]
- **输入字段配套**：ProductVO 新增 deliveryWave（配送波次 id），AddressInfoVo 新增 id（地址唯一 id）。[core:代码分析 2026-11 ProductVO.java L189-193; AddressInfoVo.java L39-43]
- **注意**：历史认知"月卡计次=mid 商家维度"已部分过时——现代码双口径并存，BRD 问"月卡次数按什么维度算"时，现状答案是 DUCC 可切的两档。代码注释写"grayTag=3 命中时下发"但实现读 DUCC 配置、无 grayTag 判断，以实现为准。[core:代码分析 2026-11 MetaData.java L539-548; MonthlyUsageStoreWaveAddrCalcConfig.java L14-22]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#4. 单卡核销主流程（UseGiftCardStrategy）` |
