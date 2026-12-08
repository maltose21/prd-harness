# jd-sep 职责边界（积分兑换平台主仓 / 京豆消费方）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/16-jd_sep.md（代码深读分析）+ jd-sep 源码逐行确认。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/枚举）作 file:line 证据，PRD 输出仍遵循全文业务语言。

## 一句话定位

SEP（积分兑换平台 Score Exchange Platform）是京东**商业化积分商城主仓**，为七鲜/青绿计划/伊藤/PLUS/店铺会员等多业务线提供"积分兑换商品/优惠券/京豆/权益"的全链路能力。**SEP 与京豆的关系是"消费方"**：把京豆当作 6 种积分渠道之一（京豆渠道，code=6），通过京豆商业化接口（JPOS）完成积分查询/扣减/发放/回滚；同时也能把"京豆"当作一种**被兑换的商品**发给用户（积分换豆）。SEP **不是京豆的提供方/记账方**。[16-jd_sep.md §1；ScoreChannelSupplierEnum.java:37]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 兑换单 / 兑换生命周期 | **jd-sep** | ProduceStatusEnum.java:12-49 |
| 积分扣减 / 回滚状态 | **jd-sep** | ScoreOptStatusEnum.java:12-41 |
| 6 渠道积分适配路由 | **jd-sep** | ScoreChannelSupplierEnum.java:10-38 |
| 京豆多租户调用配置（DUCC，非余额台账） | **jd-sep** | JingBeansConfigInfo.java:15-24 |
| 京豆余额 / 账户 | ❌ 京豆服务侧（jifen-soa） | 16-jd_sep.md §10 |
| 京豆有效期 / 过期分桶 / 营销豆vs普通豆记账口径 | ❌ 京豆服务侧（marketingbeans/JPOS） | 16-jd_sep.md §10 |

> **消费京豆，不持有京豆余额/账户/有效期 SoT**；本仓只记录"如何调用京豆"（接口契约、双成功码、回滚两步法、专用回滚二级业务编号、多租户豆池配置）。涉及"京豆余额/有效期/过期分桶/营销豆vs普通豆记账口径"的真相不在本仓，应查京豆域（jifen-soa/marketingbeans/JPOS）。

## 做什么（职责清单）

- **京豆余额查询（多租户）**：按业务组+豆类型从 DUCC 匹配豆池配置，调京豆查余额接口。[JingBeanServiceImpl.java:88-129（青绿）、SevenFreshSupplier.java:57-77（七鲜）、JdGreenScoreServiceImpl.java:66-87]
- **积分扣减（兑换支付）**：兑换下单时扣减用户京豆，成功码/幂等码均视为成功。[SevenFreshSupplier.java:79-124、ScoreAdapterNewSupplier.java:231-244]
- **京豆发放（积分换豆）**：用户用积分兑换"京豆"商品时，异步任务调发豆接口给用户发豆。[JingBeanFacadeServiceImpl.java:56-94、SendJingBeanHandler.java:58-82]
- **积分回滚（兑换失败/取消）**：两步法——先二次扣减确认幂等态，再用新 uuid 调回滚接口，走专用"回滚二级业务编号"区分台账。[SevenFreshSupplier.java:126-169、ScoreRollBackHandler.java:77-122]
- **京豆发放回滚**：发放类操作的逆向冲正（operateType=发放）。[ScoreAdapterNewSupplier.java:176-191、SupplierHolder.java:418-448]
- **即将过期积分查询**：查询用户即将过期的京豆明细与总额（固定 tenantId=1024/buId=301）。[JingBeanServiceImpl.java:160-215]
- **豆池信息查询**：查询豆池余额/总量/有效期/营销标识/业务层级，用于运营配置校验。[JingBeanFacadeServiceImpl.java:96-130]
- **积分流水明细查询**：分页查询用户京豆交易流水。[JingBeanServiceImpl.java:131-158、ScoreAdapterNewSupplier.java:99-117]
- **6 渠道积分适配（Supplier 模式）**：京豆是 6 渠道之一，按业务组路由到对应 Supplier。[ScoreChannelSupplierEnum.java:10-38、SupplierHolder.java:188-195]
- **京豆商品上架豆池校验**：配置"京豆"商品时实时查豆池确认有效，失败阻断上架。[WareCustomAddHandler.java:470-476、WareCustomServiceImpl.java:445-463]
- **兑换单全生命周期状态机**：兑换中/成功/失败/库存已回滚/取消中/已取消/待支付/已发货等。[ProduceStatusEnum.java:12-49]
- **积分扣减状态机**：无需扣减/待扣减/扣减失败/已扣减/待回滚/已回滚/无需回滚。[ScoreOptStatusEnum.java:12-41]
- **异步任务引擎（37 种任务类型）**：发豆/发券/下单/回滚/同步等，Worker 定时扫描执行（业务码 1-34 连续 + saas 变体 51 + 测试/探针 999/1000）。[TaskTypeEnum.java:14-170]
- **取消兑换的回滚类型分流**：全回滚（回滚积分+作废权益）vs 仅回滚积分。[RollBackTypeEnum.java:12-18、CancelExchangeServiceImpl.java:569-595]

## 不做什么（边界）

- **不做京豆余额记账/台账落库** —— 京豆余额、有效期、过期分桶、营销豆vs普通豆口径的真相在京豆服务侧（jifen-soa/marketingbeans/JPOS），本仓只调接口、不记账。[16-jd_sep.md §10]
- **不做京豆的发放/扣减/过期算法** —— 仅调用京豆商业化接口（JPOS）；豆的过期分桶算法本仓无法确认。
- **不定义京豆兑换比率/定价** —— 兑换比例由各业务线配置（exchangeRatio 等），SEP 按渠道适配执行。
- **不做非京豆渠道的记账** —— CRM/万家/中移动/物流/优惠券/VOP/权益等仅作其他渠道/任务枚举，非本知识库聚焦范围。

## 在组织中的位置

- **上游（谁调用 SEP）**：
  - 青绿计划端（小程序/H5）→ SEP web-client 用户控制器：查积分/查流水/查过期。[UserController.java:102,148,260]
  - 各业务线（七鲜/伊藤/PLUS/店铺会员等）→ SEP 对外兑换服务（SepExchangeOutService）触发兑换 → 内部扣减/发放京豆。[SepExchangeOutServiceImpl.java]
  - 运营端（shop/man）→ 配置"京豆"商品时触发豆池校验。[WareCustomAddHandler.java:470-476]
- **下游（SEP 调用谁）**：
  - SEP → **京豆服务（JPOS）京豆操作接口** via JSF：查余额/扣减/发放/回滚（成功码 0000、幂等码 0004）。三个隔离豆池别名 ztcs(dou)/points-qinglv-lf(jdGreen)/xstore-history-data。[spring-config-jsf-consumer.xml:173-186]
  - SEP → **京豆服务 豆池查询接口** via JSF：豆池信息 + 豆池余额（带 token）。[JingBeanFacadeServiceImpl.java:96-130]
  - SEP → **京豆服务 过期积分查询接口** via JSF：即将过期明细。[JingBeanServiceImpl.java:160-215]
  - SEP → **积分中台 积分适配服务** via JSF：京豆走 jingDouSupplier 继承此适配层。[ScoreAdapterNewSupplier.java:75-216]
  - SEP → 其他非京豆下游（仅标注）：京东自营下单(VOP)、权益中心、京东支付、青龙物流、CRM 会员、JMQ。

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
- 京豆调用语义/三逆向语义边界 → domains/finance/knowledge/（回滚 vs 逆向退豆 vs 过期，需与京豆域交叉校验）
