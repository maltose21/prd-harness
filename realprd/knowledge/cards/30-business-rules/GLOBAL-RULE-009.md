---
schema_version: 1
id: GLOBAL-RULE-009
type: business-rule
title: global · 2026-11 横切机制补充（明细归对应域）
domain: global
tags:
- 2026-11
- 横切机制补充
- 明细归对应域
- global
- global:2026-11 横切机制补充（明细归对应域）
summary: 2026-11 横切机制补充（明细归对应域） 本节只留全局级一句话事实与指向，子域细节不复制展开（global 是横切文档）。[core:代码分析 2026-11] - 充值档位计算版本族扩容 ：目标快照静态注册表为 {0-10,12-19,21-26,101,102}，V20
  迁出静态表为独立 Spring bea…
confidence: tentative
source_refs:
- knowledge/core/global.md#2026-11 横切机制补充（明细归对应域）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:2026-11 横切机制补充（明细归对应域）
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 330
  legacy_end_line: 344
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2026-11 横切机制补充（明细归对应域）
  conclusion: 2026-11 横切机制补充（明细归对应域） 本节只留全局级一句话事实与指向，子域细节不复制展开（global 是横切文档）。[core:代码分析 2026-11] - 充值档位计算版本族扩容 ：目标快照静态注册表为
    {0-10,12-19,21-26,101,102}，V20 迁出静态表为独立 Spring bea…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 2026-11 横切机制补充（明细归对应域）

## 定义
2026-11 横切机制补充（明细归对应域） 本节只留全局级一句话事实与指向，子域细节不复制展开（global 是横切文档）。[core:代码分析 2026-11] - 充值档位计算版本族扩容 ：目标快照静态注册表为 {0-10,12-19,21-26,101,102}，V20 迁出静态表为独立 Spring bea…

## 结构
#### 2026-11 横切机制补充（明细归对应域）

> 本节只留全局级一句话事实与指向，子域细节不复制展开（global 是横切文档）。[core:代码分析 2026-11]

- **充值档位计算版本族扩容**：目标快照静态注册表为 {0-10,12-19,21-26,101,102}，V20 迁出静态表为独立 Spring bean EcardJmjyV20Service。2026-12 新增 V25（正赠金或 type=3 算法档，保留顺序/金额）与 V26（月卡升档：候选集外独立排序取赠金比例第二小，候选为空返回空，按候选归属执行双守门）；V10/V13 原语义不变。动态档位含版本化精度规则（V22 图书卡本金向上取整到元/V23 健康卡到十元/V24 超市卡四舍五入到元；E卡即买即用场景 calculateVersion 被无条件强制改写为 20 走 V20 本地决策，该场景 DUCC 配的其他计算版本不再生效；V20 贴边/上浮档赠金=round(本金×rate,1) 保留 1 位小数，与动态档位整元赠金是两条并行精度规则）。明细归 recommendation/recharge 域；静态注册不证明 V25/V26 已在运行配置启用。[core:代码分析 RechargeInfoCalculateMethodHelper.java:161-167,570-579,1237-1515，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e；CommonRechargeInfoServiceImpl.java:3374, EcardJmjyV20Service.java:696-730 2026-11]
- **档位对象 RechargePriceInfo 新增 6 字段**：rechargeUpliftRatio（本金上浮百分数）、realNameStrategy（null/0 不限/1 已实名/2 明确未实名）、strategyId（档位实验策略值，非空白须与活动 touchstoneParamValue 相等）、tierCustomerType（仅 13 要求命中人群池）、tierCrowdPoolId；rechargePriceType 新增 4=算法查询准入·固定金额推荐档位（DYNAMIC_FIXED_AMOUNT_GIFT_TYPE=4）与 5=上浮档类型（UP_PRICE_TYPE，2/3/5 型档位一并作为入参本赠金的覆盖模板）。明细归 recommendation 域。[core:代码分析 RechargePriceInfo.java:150-164, Constants.java:258,302 2026-11]
- **JmjyUpliftConstants + crowd 三元组多选**：E卡即买即用 jmjy2 上浮策略常量体系（memberType=5 上浮、userType 1 新/2 老、fundStrategy fixed/crowd、哨兵值 15次/4单=『及以上』、排序 upGiveRate 升序→rate 升序→ruleId 升序取最小返点）+ crowd 三元组（frequencyPeriod/frequencyCount/historyOrderNo）多选总开关；批量新人校验固定追加 historyOrderNo=1/2/3/4 四条打标查询（『当前第N单』命中的数据来源，historyOrderNo=0/默认仍判 isNew）。明细归 recommendation 域。[core:代码分析 JmjyUpliftConstants.java:21-161, CommonRechargeInfoServiceImpl.java:3841-3900 2026-11]
- **推荐场景配置 DUCC JSON 新增 9 字段 + 试金石实验配置**：RecommendRechargeBizSceneConfig 新增混合结算抵扣口径/跨分堆同卡种择一/最小赠金/人群池查询/并行风控透传/试金石流量层过滤/订单列表推荐 SKU 上限/文案-icon-链接模板 9 字段；活动三标结构（calWithTargetVersion/needQueryAlgorithmRechargeInfo/needValidNewUser，缺省 false）；订单列表推荐配套功能标/回填 key 组（cardRecommend*/rechargeRecommend*，{brandId}/{brandName} 模板渲染写入 extMap）。明细归 recommendation 域。[core:代码分析 RecommendRechargeBizSceneConfig.java:75,206-251, ExpKeyConstants.java:358-398 2026-11]
- **充值活动查询风控编排器**：由单入口 checkAndEraseGift 重构为三段编排 startRiskControl（查询前分叉）/completeRiskControl（查询后汇合）/cancelRiskControl（异常取消）；优先级 extMap 跳过标 > 功能标或全局开关并行 > 默认串行；风控异常/不明确一律 fail-open 不改活动结果，仅下游明确 false 才抹除赠金；旧入口保留（vendor 查询调用方维持串行时序）。明细归 shop-display §17.4/recharge 域。[core:代码分析 RechargeRiskHelper.java:82-218 2026-11]
- **API 基类业务日志（BizLogger）钩子机制**：AbstractApiService.execute() 的 finally 块统一调用新增钩子 doBizLog(param,result)（默认空实现，子类覆写；成功与异常路径均记录，BizLoggerContext.success 字段区分成败）；AbstractApiProcessService 提供静态 doBizLog 工具；UseVirtualCardService 首个接入（场景标『混合结算用卡』，记录用卡数量/商品数量），其入参校验由 useVirtualCards 非空(null) 收紧为非空集合（空列表现在被拒绝）。[core:代码分析 AbstractApiService.java:35-36,74,104-112, UseVirtualCardService.java:43-47,146-163 2026-11]
- **月卡次数明细 key 常量**：MonthlyUsedDetailKey 新增 DiscountVo.monthlyUsedDetailMap 固定 key 与计次模式常量（STORE_WAVE_ADDR/VENDER 两模式、WEEKLY 切量标），仅 grayTag=3 命中且维度完整时下发。明细归月卡域。[core:代码分析 MonthlyUsedDetailKey.java 2026-11]
- **外部 SDK 版本（目标快照 872c5a57a6a1）**：历史增量包括 user-base-export 2.4.6→2.5.4、giftcard.soa.public-client 3.2.16→3.2.24、promotion-client 0.0.78→0.0.90、gifts-sdk-outer 1.2.6→1.4.4、purchase-client 0.0.73→0.0.78-riskParam；目标 pom 当前为 `giftcard.export.sdk-finalprice=1.0.6-SNAPSHOT`、`giftcard.soa.order-client=3.1.60-SNAPSHOT`（旧快照为 3.1.59）、`hongbao-cube-client=1.25-rollback-SNAPSHOT`、`hongbao-trade-client=2.3.5-rollback-SNAPSHOT`，`virtual-card-sdk-export` 自身及 dao/manager/rpc/server/service 模块引用统一为 **1.3.21**。jmjy2 rule 透传字段实际依赖 promotion-client 0.0.90；只记录版本，不从版本号推断外部行为。[core:代码分析 2026-12 pom.xml:103-106,281-284,488-491、virtual-card-sdk-rpc/pom.xml:26-34、virtual-card-sdk-export/pom.xml:6-9、virtual-card-sdk-dao/pom.xml:14-17、virtual-card-sdk-manager/pom.xml:14-17、virtual-card-sdk-server/pom.xml:93-96、virtual-card-sdk-service/pom.xml:16-19,36-39，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]
- **LAF/DUCC 接入点切换**：由测试环境 ucc://jdos_card-1@…test.ducc.jd.local 切换为生产 ducc.jd.local 命名空间 card_center profile production，配置读取来源实质变更（影响配置是否生效的判断基准）。[core:代码分析 spring-config-ducc.xml:14 2026-11]
- **月卡一单回本功能标**：defaultSelectMonthlyStepWhenCoverFee——命中且月卡即买即用可一单回本（giftAmountCanCoverRechargeFee=true）时忽略 DUCC defaultSelectMonthlyRechargePrice 开关、主动将全部月卡充值档位纳入勾选试算。明细归月卡域。[core:代码分析 ExpKeyConstants.java:249, CommonRechargeInfoServiceImpl.java:2436-2437 2026-11]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#2026-11 横切机制补充（明细归对应域）` |
