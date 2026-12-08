---
schema_version: 1
id: MYCARDS-RULE-007
type: business-rule
title: my-cards · 八、配置开关（metaData / DUCC）
domain: my-cards
tags:
- 八
- 配置开关
- metaData
- DUCC
- my-cards
- my-cards:八、配置开关（metaData / DUCC）
summary: 八、配置开关（metaData / DUCC） 开关方法 作用域 关闭时行为 溯源 ------ ------ ------ ------ isQueryShoppingCardSwitch 汇总总开关 汇总策略整体 degradation
  [core:代码分析 QueryGiftCardBaseInfoStrate…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#八、配置开关（metaData / DUCC）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:八、配置开关（metaData / DUCC）
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 308
  legacy_end_line: 328
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 八、配置开关（metaData / DUCC）
  conclusion: 八、配置开关（metaData / DUCC） 开关方法 作用域 关闭时行为 溯源 ------ ------ ------ ------ isQueryShoppingCardSwitch 汇总总开关 汇总策略整体
    degradation [core:代码分析 QueryGiftCardBaseInfoStrate…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 八、配置开关（metaData / DUCC）

## 定义
八、配置开关（metaData / DUCC） 开关方法 作用域 关闭时行为 溯源 ------ ------ ------ ------ isQueryShoppingCardSwitch 汇总总开关 汇总策略整体 degradation [core:代码分析 QueryGiftCardBaseInfoStrate…

## 结构
#### 八、配置开关（metaData / DUCC）

| 开关方法 | 作用域 | 关闭时行为 | 溯源 |
|------|------|------|------|
| isQueryShoppingCardSwitch | 汇总总开关 | 汇总策略整体 degradation | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 370] |
| isQueryShoppingCardListSwitch | 列表总开关 | 列表策略整体 degradation | [core:代码分析 QueryGiftCardForPageStrategy.java 996] |
| isQueryShoppingCardGiftSwitch | 礼品卡（本金）查询 | 详情策略 degradation；列表/汇总该来源 SYSTEM_DEGRADATION | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 186] [core:代码分析 QueryGiftCardForPageStrategy.java 340] [core:代码分析 QueryGiftCardBaseInfoStrategy.java 197] |
| isQueryShoppingCardHongbaoSwitch | 红包（赠金）查询 | 对应来源 SYSTEM_DEGRADATION | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 334] [core:代码分析 QueryGiftCardForPageStrategy.java 328] |
| isQueryShoppingCardExpansionSwitch | 膨胀金查询 | 对应来源 SYSTEM_DEGRADATION | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 344] [core:代码分析 QueryGiftCardForPageStrategy.java 287] |
| isQueryTradeBalanceComponent | 余额组成（转赠次数） | 不查记账簿 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 224] |
| isMidBuildSwitch | vendorId 拼 mid 兼容逻辑 | 不做 mid 构建/赠金筛选 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 370, 1358] |
| getGiftCardMaxQuerySize | 批量查询上限 | checkParam 校验 idSubTypeMap size | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 108] |
| getGiftCardSupportCardList | 支持卡类型列表 | 决定 subTypeList | [core:代码分析 QueryGiftCardForPageStrategy.java 963] |
| getShoppingCardHongbaoOrgList | 红包体系白名单 | `getHongbaoOrgList` 由 subType 映射 hongbaoOrg 后，还须命中此白名单才纳入红包查询 | [core:代码分析 AbstractCommonStrategy · getHongbaoOrgList] |
| getCardTypeGroupMap / getCardTypeGroupConfig | 聚合卡配置 | 聚合卡拆分/合并 | [core:代码分析 QueryGiftCardBaseInfoStrategy.java 174] [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 559] |
| checkNeedQueryBalanceComponent(subType) | 卡类型是否支持查转赠次数 | 过滤需查余额组成的卡 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 690, 699] |

> 2026-11 新增查询类配置 isQueryRechargeInfoParallelRiskSwitch：充值活动查询并行风控总开关，默认关。同期其余新配置（E卡即买即用上浮多选开关 ecardJmjyUpliftMultiselectEnable、月卡按门店×波次×地址计次灰度 monthlyUsageStoreWaveAddrCalcConfig、用户周期频次 tag key frequencyTagKey）主归属充值/推荐与月卡域，不在本域展开。[core:代码分析 2026-11 MetaData.java 236-241, 269-281, 531-547 快照d64d594a]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#八、配置开关（metaData / DUCC）` |
