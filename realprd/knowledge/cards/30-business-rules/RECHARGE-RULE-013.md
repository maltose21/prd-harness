---
schema_version: 1
id: RECHARGE-RULE-013
type: business-rule
title: recharge · 14. 配置开关（MetaData / DU…
domain: recharge
tags:
- '14.'
- 配置开关
- MetaData
- DUCC
- recharge
- recharge:14. 配置开关（MetaData / DUCC）
summary: 14. 配置开关（MetaData / DUCC） [core:代码分析 MetaData.java] 配置字段 默认值 作用 --------- -------- ------ submitShoppingCardRechargeSwitch
  true 充值下单总开关，关闭即策略降级（degradation()=!…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#14. 配置开关（MetaData / DUCC）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:14. 配置开关（MetaData / DUCC）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 344
  legacy_end_line: 372
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 14. 配置开关（MetaData / DUCC）
  conclusion: 14. 配置开关（MetaData / DUCC） [core:代码分析 MetaData.java] 配置字段 默认值 作用 --------- -------- ------ submitShoppingCardRechargeSwitch
    true 充值下单总开关，关闭即策略降级（degradation()=!…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 14. 配置开关（MetaData / DU…

## 定义
14. 配置开关（MetaData / DUCC） [core:代码分析 MetaData.java] 配置字段 默认值 作用 --------- -------- ------ submitShoppingCardRechargeSwitch true 充值下单总开关，关闭即策略降级（degradation()=!…

## 结构
#### 14. 配置开关（MetaData / DUCC）

`[core:代码分析 MetaData.java]`

| 配置字段 | 默认值 | 作用 |
|---------|--------|------|
| submitShoppingCardRechargeSwitch | true | 充值下单总开关，关闭即策略降级（degradation()=!该开关）`[core:代码分析 SubmitGiftCardRechargeStrategy.java degradation 313-316][core:代码分析 MetaData.java 236-237]` |
| submitCheckRechargeInfoSwitch | **false** | 提单档位校验开关（见§4.1），关闭时 checkRechargeInfo 直接放过 `[core:代码分析 MetaData.java 242]` |
| asyncRechargeOn | true | 异步充值守护任务开关 `[core:代码分析 MetaData.java 399-400]` |
| asyncRechargeTaskLockPeriod | 5（秒） | 异步任务分布式锁过期时间 `[core:代码分析 MetaData.java 435-436]` |
| rechargeRetryTimes（rechargeRetryTimesLimit） | 5 | 充值重试次数上限，超限置 RETRY_FINAL_DONE `[core:代码分析 MetaData.java 444-445]` |
| rechargeOrderScanPeriod | 60（秒） | 判定订单处于中间状态（可重试）的停留时长 `[core:代码分析 MetaData.java 450-451]` |
| exceptionJobSwitch | true | 异常数据监控扫库开关 `[core:代码分析 MetaData.java 456-457]` |
| exceptionJobStatusList | freezeSuccess,preAllocateSuccess,consumeHongBaoSuccess | 异常中间态扫描列表 `[core:代码分析 MetaData.java 462-463]` |
| exceptionJobStatusPeriod | 60（秒） | 异常中间态停留阈值 `[core:代码分析 MetaData.java 467-468]` |
| exceptionJobLongTimeStayStatusList | giftCardChargeApplySuccess | 长时间停留异常态 `[core:代码分析 MetaData.java 472-473]` |
| exceptionJobLongTimeStayPeriod | 300（秒） | 长时间停留阈值 `[core:代码分析 MetaData.java 477-478]` |
| rechargeActivityConfig | 空Map | 充值活动配置（品牌饭卡 mid 路由用 cardType/memberBizType/memberSubBizType）`[core:代码分析 MetaData.java 667-680]` |
| rechargeSupportCardList | [1081,1082,1084] 超市/时尚/外卖卡 | 走礼品卡查档位的卡子类型白名单 `[core:代码分析 MetaData.java 258]` |
| rechargeECardSupportCardList | [E卡subTypeId] | 走促销(E卡)查档位的卡子类型白名单 `[core:代码分析 MetaData.java 261]` |
| defaultShoppingCardRechargeUrlConfigMap | — | 按 subType 拼充值链接的模板配置（查档位拼 url 用） `[core:代码分析 MetaData.java]` |
| enableSelectRechargePrice | true | 是否启用选档逻辑 `[core:代码分析 MetaData.java 682-685]` |
| correctHongBaoExpireTime | false | 红包冲正是否处理过期时间 `[core:代码分析 MetaData.java 877-880]` |
| queryRechargeInfoParallelRiskSwitch | **false** | 充值活动查询全局并行风控总开关（2026-11 新增；详见 §1.1a）`[core:代码分析 2026-11 MetaData.java:239-240]` |
| ecardJmjyUpliftMultiselectEnable | **true** | E卡上浮策略 crowd 三元组多选总开关（2026-11 新增）。⚠️ JavaDoc 声明"false=回退单值"，但实现中仅出现于 debug 日志，parseCsv 多选匹配无条件生效——该开关当前不改变匹配语义 `[core:代码分析 2026-11 MetaData.java:275-279; EcardJmjyV20Service.java:135]` |
| monthlyUsageStoreWaveAddrCalcConfig | 空（灰度关） | 月卡按门店×配送波次×地址计次灰度配置 {globalEnable, bizTagSet}（2026-11 新增；机制详见 meal-card.md §3.5a）`[core:代码分析 2026-11 MetaData.java:537-549]` |
| frequencyTagKey | "2241935" | 用户 tags 周期频次数据 key（2026-11 新增），value 格式如 "3;0,7;0,15;2,30;5,60;8"（周期天数;次数 CSV）`[core:代码分析 2026-11 MetaData.java:565-568]` |
| shoppingCardRechargeCrowdPoolMap | 空 Map | 充值推荐人群池配置 Map<活动类型code, 池ID列表 JSON>（2026-11 新增；消费详见 recommendation.md 人群池章节）`[core:代码分析 2026-11 MetaData.java:1429-1432]` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#14. 配置开关（MetaData / DUCC）` |
