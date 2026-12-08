---
schema_version: 1
id: GLOBAL-RULE-006
type: business-rule
title: global · 全局配置开关（LAF 配置中心，@LafValu…
domain: global
tags:
- 全局配置开关
- LAF
- 配置中心
- '@LafValue'
- 动态热更新
- global
- global:全局配置开关（LAF 配置中心，@LafValue 动态热更新）
summary: 全局配置开关（LAF 配置中心，@LafValue 动态热更新） 核心配置类 com.jd.trade.card.service.config.MetaData 。[来源:研发文档 09-配置与开关.md] 业务功能开关 开关
  关闭影响 ------ --------- asyncRechargeOn 异步充值总开关…
confidence: tentative
source_refs:
- knowledge/core/global.md#全局配置开关（LAF 配置中心，@LafValue 动态热更新）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:全局配置开关（LAF 配置中心，@LafValue 动态热更新）
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 243
  legacy_end_line: 300
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 全局配置开关（LAF 配置中心，@LafValue 动态热更新）
  conclusion: 全局配置开关（LAF 配置中心，@LafValue 动态热更新） 核心配置类 com.jd.trade.card.service.config.MetaData 。[来源:研发文档 09-配置与开关.md] 业务功能开关
    开关 关闭影响 ------ --------- asyncRechargeOn 异步充值总开关…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 全局配置开关（LAF 配置中心，@LafValu…

## 定义
全局配置开关（LAF 配置中心，@LafValue 动态热更新） 核心配置类 com.jd.trade.card.service.config.MetaData 。[来源:研发文档 09-配置与开关.md] 业务功能开关 开关 关闭影响 ------ --------- asyncRechargeOn 异步充值总开关…

## 结构
#### 全局配置开关（LAF 配置中心，@LafValue 动态热更新）

> 核心配置类 `com.jd.trade.card.service.config.MetaData`。[来源:研发文档 09-配置与开关.md]

##### 业务功能开关

| 开关 | 关闭影响 |
|------|---------|
| asyncRechargeOn | 异步充值总开关；关闭后 AsyncRechargeDaemonJob 不执行，待充值订单积压 |
| queryRechargeOrderOn | 关闭后查询充值订单接口返回空 |
| queryShoppingCardRechargeInfoSwitch | 关闭后不查询购物卡充值档位 |
| submitShoppingCardRechargeSwitch | 关闭后充值提交接口拒绝 |
| applyTransferRechargeSwitch | 关闭后膨胀金转充值接口拒绝 |
| recommendShoppingCardRechargeInfoSwitch | 关闭后推荐充值接口返回空 |
| tradeWithHongBaoOn | 关闭后用卡/回滚跳过红包处理 |
| selectMarketingSubAssetOn | 关闭后选卡不计算营销赠金 |
| claimFundRetryOn | 关闭后认款重试 Job 不执行，异常数据不自动修复 |
| xbpAgentOn | 关闭后 XBP AI Agent 询问 Job 不执行 |
| exceptionJobSwitch | 关闭后异常数据监控 Job 不执行 |
| queryRechargeOrderForTypeOn | 默认 true；关闭后按类型查询充值订单关闭 |
| submitCheckRechargeInfoSwitch | 默认 false；控制提单充值是否校验档位 |
| selectGiftCardWithMarketingSubAsset | 默认 false；控制试算营销赠金是否下沉到礼品卡 |
| queryMonthlyCardRechargeInfoSwitch | 默认 true；关闭后月卡充值档位查询关闭 |
| globalRetryOn | 默认 false；全局重试开关 |
| midBuildSwitch | mid 构建开关 |
| groupRecommendRechargeInfoOn / cardMixRecommendForPDPOn | 群组推荐 / PDP 混推开关 |
| 「我的京东」查询开关族 | queryShoppingCard{List/Gift/Hongbao/Expansion/CSKRecharge}Switch、queryHongBaoSwitch、queryRetailHongBao{,Balance,List,Detail,History}Switch、queryBaiTiaoHongBao{,Balance,List,Detail,History}Switch，均默认 true |

> 上列开关默认值以代码 @LafValue 声明为准。[core:代码分析 MetaData.java 多处]

##### 阈值/限制参数

| 参数 | 默认值 | 影响 |
|------|--------|------|
| rechargeRetryTimesLimit | 5次 | 超过后充值订单标记 RETRY_FINAL_DONE 终态 |
| rechargeOrderScanPeriod | 60秒 | 超过此时长的中间状态订单被 Worker 捡起 |
| asyncRechargeTaskLockPeriod | 5秒 | 异步充值分布式锁过期时间 |
| exceptionJobStatusPeriod | 60秒 | 异常状态订单监控阈值 |
| exceptionJobLongTimeStayPeriod | 300秒 | 等待状态长时间停留告警阈值 |
| giftCardMaxQuerySize | 20 | 礼品卡单次查询最大返回数 |
| hongbaoBatchSelectSize | 20 | 红包试算单批次数量 |
| syncQueryRetailBalanceTimeout | 500ms | 零售红包余额查询超时（超时返回空）|
| queryRechargeInfoParallelRiskSwitch | false | 充值活动查询全局并行风控开关（2026-11 新增）：true 时充值活动查询走串/并行风控编排器（startRiskControl/completeRiskControl/cancelRiskControl），明细归 shop-display/recharge 域 [core:代码分析 MetaData.java:238-240 2026-11] |
| ecard_jmjy_uplift_multiselect_enable | true | E卡即买即用 jmjy2 crowd 三元组多选总开关（2026-11 新增），明细归 recommendation 域 [core:代码分析 MetaData.java:276-279 2026-11] |
| uservo.frequency.tag.key | "2241935" | 周期频次营销标签 tag key（2026-11 新增），value 格式 "3;0,7;0,15;2,30;5,60;8"，明细归 recommendation 域 [core:代码分析 MetaData.java:565-568 2026-11] |

##### 结构化业务配置（JSON）

> LAF 中以 JSON 下发的结构化配置索引（部分属推卡/推档域，横切价值高）。[core:代码分析 MetaData.java]

walmartVenderId（沃尔玛商家id）、bjBalanceLimitForCardType（各卡种余额下限）、cardTypeGroupConfig、cardTypeBalanceComponentConfig、rechargeActivityConfig、recommendRechargeBizSceneConfigs(+B)、shoppingCardRecommendTouchstoneConfig(+B)、jmjyRelatedConfigForCardTypeMap、defaultShoppingCardRechargeUrlConfigMap、agentConfigSet、xbpConfig、shoppingCard.giftCardSupportCardList/hongbaoOrgList/rechargeInfo.SupportCardList、ecard.rechargeInfo.SupportCardList。2026-11 新增 2 个 JSON 结构化配置：**monthlyUsageStoreWaveAddrCalcConfig**（月卡按门店×波次×地址计次灰度：globalEnable 全局开关 + bizTagSet 场景标白名单，计次细节归月卡域）、**shoppingCardRechargeCrowdPoolMap**（JSON Map<活动类型码, List<人群池ID>>，默认空 Map 不发起人群查询；配置后按场景 needQueryCrowdPool=true 提交异步人群池查询，1000ms 上限汇合，失败/超时写空 Map 按未命中处理——注意：已提交查询但结果为空时上层将该场景判为『获取人群池结果流程异常』提前终止推荐，只有未提交查询才按未命中继续；明细归 recommendation 域）。[core:代码分析 MetaData.java:537-549,1426-1432 2026-11]

##### 分表配置

全局分表 200 张（pin 哈希取模），Worker 扫描表数 200 张；特定 Service 场景分表 2 张。[来源:研发文档 09-配置与开关.md]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#全局配置开关（LAF 配置中心，@LafValue 动态热更新）` |
