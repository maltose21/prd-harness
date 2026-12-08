# point-shop-sep-score 职责边界（SEP 店铺积分操作中台 / 京豆消费方）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/24-point_shop_sep_score.md（codegraph + 源码逐行确认）+ point-shop-sep-score 源码 file:line 核对。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/枚举）作 file:line 证据，PRD 输出仍遵循全文业务语言。
> 表外仓 / 共享中台仓，包名 `com.jd.sep.score`，应用名 `jd-sep-score`。

## 一句话定位

SEP 店铺积分操作中台：为京东国际化 / SEP 电商体系（伊藤 YT、兑欧 DuiOu、商羚等多业务方）提供**店铺积分**的发放、消费、回滚、冻结解冻、风控审批、限额管控与流水统计。**管理对象是店铺积分（shop score）而非京豆**；自身不记账积分余额——发放/消费/回滚的实际加减委托下游店铺积分系统执行，本仓只负责规则校验、风控、冻结、流水记账与统计。**与京豆的关系是"上游只读消费方"**：声明了京豆中台的每月积分限额查询、京豆抵扣规则查询/编辑接口，但这些接线**当前为休眠状态（consumer 声明 + 字段注入，无活跃调用方）**，不直接增减京豆余额。[arch-analysis §1、§10；MonthlyQuotaUtil.java:38-88；唯一注入点 ScorePrivateQueryInfoHandler.java:32 未调用]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 积分变更流水（店铺积分台账） | **point-shop-sep-score** | se_score_change 表；ScoreChangeConsumerHandler.java:73-129 |
| 冻结积分台账 | **point-shop-sep-score** | sep_score_freeze 表；SepScoreFreezeManagerImpl.java:58-165 |
| 计划维度发放/消费统计（限额校验依据） | **point-shop-sep-score** | se_score_sta_plan 表；ScoreStaPlanManagerImpl.java:48-160 |
| 风控用户/订单等级与审批记录 | **point-shop-sep-score** | se_risk_user / se_risk_order；RiskUserManagerImpl.java:57-233 |
| 店铺积分余额本身 / 用户总积分 / 积分明细 | ❌ 下游店铺积分系统（sep-shop） | SepScoreOperateQueryServiceImpl.java:34-70（透传） |
| 京豆余额 / 账户 / 有效期 / 过期分桶 / 营销豆vs普通豆记账口径 | ❌ 京豆服务侧（jifen-soa / marketingbeans / JPOS） | arch-analysis §10 |
| 京豆每月积分限额 / 京豆抵扣规则（运行态真源） | ❌ 京豆中台（jpos-jingbean） | MonthlyQuotaUtil.java:47,78（查询方，⚠️ 休眠未调用）；consumer.xml:67-78 |

> **消费京豆，不持有京豆余额/账户 SoT**；自身 SoT 为店铺积分流水/冻结台账/计划统计/风控记录。涉及"京豆余额/有效期/过期分桶/营销豆vs普通豆记账口径"的真相不在本仓，应查京豆域（jifen-soa / marketingbeans / JPOS）。
> 边界澄清（避免误判 SoT）：
> - **店铺积分余额的实际加减与持有不在本仓**：发放/消费/回滚最终委托下游 sep-shop 的店铺积分操作服务执行；本仓只记流水/冻结/统计/风控。[BR-SEPSCORE-09/35]
> - **京豆抵扣规则系列接口涉及的是"京豆在 SEP 积分兑换中的抵扣规则配置"**，是否纳入京豆知识库「抵扣/兑换」边界，⚠️ 提请 PM/产研确认（避免把店铺积分规则误并入京豆余额/发放/过期体系）。[arch-analysis §10]

## 做什么（职责清单）

- **积分发放（income）能力编排**：黑名单→防重幂等→订单防重→查积分计划→风控规则→（冻结 or 直发）→失败补偿→统一清理，11 个能力点串成固定链路；任一前置校验非成功即中断返回。[BR-SEPSCORE-01；IncomeScoreDomainServiceImpl.java:34-136]
- **积分消费（consume）能力编排**：黑名单→防重→幂等查询命中即返回→构造变更原因→风控→（>0 才扣）扣减→记流水。[BR-SEPSCORE-06/07/08；ConsumeScoreDomainServiceImpl.java:49-82]
- **店铺积分实际加减委托下游**：发放/消费/发放回滚/消费回滚最终调用下游店铺积分操作服务执行加减，本仓为委托记账方。[BR-SEPSCORE-09；IncomeScoreSaveServiceImpl.java:46、ConsumeScoreHandleExtImpl.java:34]
- **积分发放回滚（逆向）**：支持"发放回滚"与"冻结积分回收"两条路径，含退款金额≤原消费金额校验、幂等、部分回滚（按是否带冻结记录区分走哪条）。[BR-SEPSCORE-10/11/12；ScoreRollBackIncomeOperateHandler.java:94-232]
- **积分消费回滚（返还）**：校验是否消费过、是否已回滚过，仅"营销活动/其他"两类渠道支持，委托下游执行返还。[BR-SEPSCORE-13/14；ScoreRollBackConsumeOperateHandler.java:73-138]
- **积分冻结 / 延迟发放**：发放时若有解冻时间则记冻结台账（冻结中），不立即到账；按商品属性/自定义时间/不冻结三类冻结策略。[BR-SEPSCORE-04/23；IncomeScoreFreezeServiceImpl.java:56-140]
- **冻结到期自动解冻**：定时任务用分布式锁分页扫描到期冻结记录，逐条解冻，单条失败不阻塞其余。[BR-SEPSCORE-24；UnfreezeScoreWorker.java:48-95]
- **解冻事务（一笔冻结→三写）**：冻结记录置成功 + 插"解冻"流水 + 插"消费返利获得（发放）"流水，三步原子。[BR-SEPSCORE-25；SepScoreFreezeManagerImpl.java:107-165]
- **积分限额管控（日限额 + 计划总限额）**：DB 校验总限额，Redis+Lua 原子脚本校验日限额，超限回滚增量并报错。[BR-SEPSCORE-20/21/22；ScoreStaPlanManagerImpl.java:48-160]
- **用户风控等级管理 + 风控订单审批**：用户正常/疑似/确认风险/白名单四级；订单允许/延迟/禁止兑入三态；仅延迟态需审批，审批为风险则入黑名单；延迟到账有自动到账兜底。[BR-SEPSCORE-27~30；RiskUserManagerImpl.java:57-233、RiskOrderManagerImpl.java:44-160]
- **黑名单管理 + 发放/消费前校验**：通用黑名单 + 伊藤 YT 独立配置黑名单（命中不报错、空操作放行）。[BR-SEPSCORE-31；IncomeScoreBlackUserCheckYtImpl.java:23-34]
- **积分流水异步记账**：流水经消息队列异步落库并更新计划统计表，按流水 id 去重保证消费幂等。[BR-SEPSCORE-33/34；ScoreChangeConsumerHandler.java:73-129]
- **流水查询双源（DB / ES 开关切换）**：按配置开关从 ES 或 DB 读流水/统计。[ScoreChangeServiceImpl.java:50-167]
- **用户积分余额查询（委托下游）**：用户总积分与明细查询透传下游店铺积分系统。[BR-SEPSCORE-35；SepScoreOperateQueryServiceImpl.java:34-70]
- **任务型积分发放**：浏览/加购/预约/关注/品牌入会/商羚浏览评论/关注频道等任务渠道，按奖励规则发放。[BR-SEPSCORE-32；ScoreChannelTypeEnum.java:14-146]
- **京豆每月限额 / 京豆抵扣规则查询（声明调京豆中台，当前休眠）**：声明了经京豆中台查询月限额与豆抵扣规则明细的能力，但该能力当前无活跃调用方（唯一注入点私有积分查询入口未调用），属休眠接线。[BR-SEPSCORE-36；MonthlyQuotaUtil.java:38-88；ScorePrivateQueryInfoHandler.java:32 未调用]
- **外部按计划名操作接口**：伊藤等外部方按计划名发放/消费/回滚，内部转计划 ID 后复用主链路。[BR-SEPSCORE-38；ScoreOutIncomeByPlanNameHandler.java:69,150]

## 不做什么（边界）

- **不持有/不记账积分余额本身**：店铺积分余额的实际加减与持有委托下游 sep-shop（本仓只记流水/冻结/统计/风控）。
- **不增减京豆余额**：与京豆只发生"查月限额 / 查·编辑京豆抵扣规则"的交互，不调用京豆发放/消费/过期账务。
- **不做京豆余额、京豆有效期、营销豆/普通豆分桶、京豆过期计算**（归京豆域 jifen-soa / marketingbeans）。
- **不做积分定价、商品/优惠券兑换履约、前端展示、支付结算**（归 SEP 兑换主仓 / 履约 / 结算）。

## 在组织中的位置

- **上游（调我）**：伊藤 YT、兑欧 DuiOu、商羚等业务方（经 SepScoreService 主入口或 SepScoreOutService 按计划名）发起店铺积分发放/消费/回滚/解冻；风控/场景配置/任务/计划管理类后台。
- **下游（我调）**：
  - 店铺积分系统 sep-shop（SepShopScoreOperateService / SepShopScoreOperateQueryService）—— **实际积分加减 + 余额明细查询**（本仓委托记账方）。
  - **京豆中台 jpos-jingbean（BeanDeductRuleQueryJsfFacade / BeanDeductRuleEditJsfFacade）—— 声明了查每月积分限额、查询/编辑京豆抵扣规则接口（当前为休眠接线：consumer 声明 + 字段注入，无活跃调用方，未行使）**。
  - sep 基础（SepBusinessService / SepService）查业务身份标识；sep-external-api 查冻结积分余额；pop-vender-center 查商家/商铺信息；material 投放平台查广告组/商品组（任务型积分）；seckill 关注组件（关注任务）。

## 租户隔离架构（多业务方）

基于 PaaS 分层 + 垂直扩展点：`Handler(api/handler) → DomainService(paas-core, ability 编排) → SPI Ext(paas-horz-standard / paas-vert-yt) → Adapter → 下游 sep-shop`。标准业务（京兑 Jingdui）走水平扩展默认行为，伊藤 YT / 兑欧 DuiOu 各有垂直扩展模块覆盖差异（如独立黑名单），新业务方接入不改核心编排。[arch-analysis §2]

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
