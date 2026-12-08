# jingbean-core 职责边界（京豆用户维度核心交易服务）

> 单应用真实系统事实层。来源：源码 ~/jd-repos/jingbean-core 直接分析（seed `_seed-06-jingbean_core.md` 起点 + codegraph/Read 补全）。
> 本应用为"代码真相"，保留代码级标识符（类名/方法/表名）仅供内部验证，PRD 输出不出现。

## 一句话定位

京豆用户维度核心交易服务：承接统一支付 SPI 的京豆扣减/回滚/退款（TCC 两阶段事务模型）、京豆抵扣规则计算与 SKU 维度拆分、外部积分兑换京豆。在统一支付链路上直接读写共享的京豆账户/营销豆/流水库，自持 TCC 事务准备台账，保障京豆资产交易的资金安全与幂等。[源码 AssetTradePayServiceImpl / AbstractTransactionService]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 统一支付京豆交易编排状态（扣/回滚/退 两阶段决议） | jingbean-core | AssetTradePayServiceImpl:97-186, TransactionCommenBean:72-101 |
| TCC 事务准备台账（在途借贷 + 待提交/已提交/已回滚） | jingbean-core | jingbean_prepare 表 + JingbeanPrepareMapper.xml |
| 京豆抵扣计算执行结果 + SKU 金额拆分（统一支付链路内运行态） | jingbean-core | BeanDeductionRuleService:59-87, BeanDeductionRuleBaseService:641-733, JingBeanDeductionFacadeImpl |
| 积分兑换京豆流水与状态机 | jingbean-core | points_trans_log 表 + JingBeanTransFacadeImpl:71-188 |
| 京豆余额、营销豆台账、交易流水（物理库） | **共享库（marketingbeans 为台账 SoT）** | jingbean-core 在统一支付链路直接读写同库，非自持 SoT |

> 关键边界：jingbean-core 在**统一支付链路**上直接操作共享数据库（用户账户表 UserAccounts、营销豆 marketing_bean/_detail、流水 TransactionDetail、防重码 transactioncode），与 marketingbeans 共用同一套分库分表（参见 data-model.md）。但**余额/台账的逻辑 SoT 仍归 jifen-soa/marketingbeans**；抵扣计算与积分兑换路径下，余额读取和发/扣豆经 JSF 调 jifen-soa（JingBeanJsfFacade）。jingbean-core 自持的 SoT 仅是「统一支付交易的 TCC 编排状态」「抵扣计算结果」「兑换流水」。
>
> 抵扣计算 SoT 与同域 bean-deduction-rule 的划界：抵扣引擎代码（BeanDeductionRuleBaseService 1438 行 + BeanDeductionRuleService）物理在本仓，故本仓持「抵扣计算执行/SKU 拆分结果」（统一支付链路运行态真源）；bean-deduction-rule 持「抵扣规则配置 + 结算 client SDK 编排」（该仓 referencedSourceOfTruth 亦自承"规则表达式运行态真源在下游 jingbean 核心"）。两侧不重复声明同一 SoT。

## 做什么（职责清单）

- **统一支付 SPI 扣豆（preparePay）**：实现 `AssetTradePayService.preparePay`，TCC prepare 阶段完成扣减。区分当年/明年营销豆，按"先过期先扣"策略（年底命中特定日期且开关开时插入"年底过期普通豆"层），事务内扣账户余额 + 插不可见用豆流水 + 记 TCC 借贷关系。[AssetTradePayServiceImpl:97-128, ConsumeBeansService:218-621]
- **统一支付 SPI 回滚豆（prepareReverse）**：实现 `prepareReverse`，按原订单交易明细逐笔逆向回滚。区分营销豆发放回滚（批次作废 state=4）、营销豆消费回滚（异步任务）、普通豆发/扣回滚。[AssetTradePayServiceImpl:138-152, RollbackBeanService:158-295/559-590]
- **统一支付 SPI 退豆（prepareRefund）**：实现 `prepareRefund`，支持普通豆退款（同步发豆）、营销豆退款（写逆向任务异步处理）、换货场景京豆转移（旧单退回 + 新单扣减）。父单维度分布式锁防并发、超发校验。[AssetTradePayServiceImpl:162-186, RefundServiceImpl:72-117/232-277]
- **TCC 两阶段提交/回滚（commit/rollback）**：实现 `commit`/`rollback`，统一分发器按事务方法类型（发/扣/回滚/退）路由到对应二阶段处理，乐观锁防并发、空回滚悬挂防护。[AssetTradePayServiceImpl:381-429, TransactionCommenBean:72-273]
- **京豆抵扣规则计算 + SKU 拆分（deductionRuleCalcAndSplit）**：按用户京享值/站点/渠道/SKU 商品标等匹配抵扣规则，算可抵扣京豆数与抵扣金额，按整单或 SKU 维度拆分（仅站点与京豆 deductionMode 均=2 才走 SKU 维度）。支持无感换货原单信息校验。[JingBeanDeductionFacadeImpl:57-90, BeanDeductionRuleService:59-87, BeanDeductionRuleBaseService:371+]
- **积分兑换京豆（transToJingbean）**：将外部积分（如七鲜分）按 DUCC 配置汇率换算为京豆，含幂等（流水查重）、防刷（余额一致性/进位校验）、失败重试。区分存量转（扣积分→发京豆）、负账户转（强扣京豆→发积分）、补发（仅发积分）。[JingBeanTransFacadeImpl:71-188]
- **营销豆退款 Work 任务（refundTaskHandle）**：消费退款逆向任务，分批计算过期营销豆金额/实退金额/转移金额，超阈值/超上限改发普通豆，发送退款结果 MQ、风险监控 MQ。[JingBeanWorkFacadeImpl, RefundTaskServiceImpl:108-225]
- **用户京豆查询门面（color 网关）**：对外暴露余额查询、流水查询、过期列表、送豆订单/手动领取、待评价待晒单查询入口（接口定义在本仓 api，实现在调用方 portlet/color 层，本仓未含 impl）。[JingBeanGatewayFacade.java]
- **分库分表路由**：按用户 pin 哈希路由到多库多表（dbIndex=hash%(库数×表数)/表数，tableIndex=hash%表数+1），支持主从读写分离与手动路由。[JingBeanDBRouterNewImpl:24-58, TransactionCommenBean:75]

## 不做什么（边界）

- **不做京豆账户/营销豆/流水的逻辑定义与对外账务引擎**——余额/台账逻辑 SoT 归 jifen-soa/marketingbeans；本仓只在统一支付链路直接读写同库，抵扣/兑换路径经 JSF 调 jifen-soa。
- **不做抵扣规则的定义与配置**——规则由外部规则服务（BeanDeductionRuleQueryApi，jpos 侧）提供，本仓只查询并计算。
- **不做积分兑换汇率定价**——汇率由 DUCC（getTransJingbeanRate）配置，本仓只校验与换算。
- **不做营销活动规则定义**——活动规则查询经 ActivityRuleService（底层 jpos 规则），本仓做存在性/状态/有效期校验。
- **不做京豆定价、前端展示、用户等级计算**（全局边界，见 ../_overview.md / domains/finance）。
- **不实现充值 SPI**——`AssetTradeRechargeServiceImpl` 全部方法 return null（占位未实现）。[AssetTradeRechargeServiceImpl:26-49]

## 在组织中的位置

- **上游（触发方）**：
  - 统一支付（finance-unified-payment）经 SPI 调 `preparePay/prepareReverse/prepareRefund/commit/rollback`——结算页扣豆、卡单撤销回滚、售后退款。
  - 结算页/交易中台经 `JingBeanDeductionFacade.deductionRuleCalcAndSplit`——下单前算可抵扣京豆并拆 SKU。
  - 外部合作方（如七鲜）经 `JingBeanTransFacade.transToJingbean`——自有积分兑换京豆。
  - 营销豆退款任务调度经 `JingBeanWorkFacade.refundTaskHandle`——MQ/定时驱动的逆向退款分批处理。
- **下游（被调方/依赖）**：
  - jifen-soa（JingBeanJsfFacade JSF）：`balanceBeans`（抵扣计算查余额、积分兑换查/发/扣）、`incomeBeans`/`consumeBeans`/`enforceConsumeBeans`（兑换发豆/扣豆/强扣）。[JingbeanBaseServiceImpl:46-76, JingBeanTransFacadeImpl:362-524]
  - 交易中台（OrderRelationService JSF）：`getRelatedOrderTreeById`——退款时由子单号查父单号。[OrderRelationRpcServiceImpl:31-42]
  - OCS 拆分服务（OcsCalculationService）：抵扣计算后按 SKU 维度拆京豆金额。[BeanDeductionRuleService:48]
  - 外部规则服务（BeanDeductionRuleQueryApi JSF）：查抵扣规则表达式。[RuleQueryApiImpl:40-66]
  - JimDB（CacheService/CacheMarketingService）：幂等扣豆/回滚金额缓存、用户余额缓存、退款父单分布式锁、空回滚悬挂标记。
  - DUCC：黑名单/年底过期开关/兑换汇率/退款降级/营销豆切量等动态配置。
  - JMQ（marketingbeans producer）：退款结果消息、风险监控消息、豆池比对消息。[MarketMqServiceImpl:23-110]
  - JPOS 过期服务（JposExpireRpcService）：扣豆时查年底过期普通豆量。[ConsumeBeansService:342]

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
- 豆种差异 / 三逆向语义 → domains/finance/knowledge/bean-types.md, reverse-semantics.md
