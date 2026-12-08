# point-shop-sep-score 接口契约（api）

> 单应用真实接口事实层。来源：arch-analysis §3/§7（能力 + 跨系统调用）+ spring-jsf-provider.xml / spring-jsf-consumer.xml + 源码 file:line 核对。
> 技术名（服务名/方法名）仅作 file:line 证据，PRD 输出遵循全文业务语言。

## 核心 Service 入口（point-shop-sep-score 侧，上游调我）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| SepScoreService | 店铺积分发放/消费/回滚/解冻主入口 | BR-SEPSCORE-01/06/09/10 |
| SepScoreOutService | 外部方按计划名（scorePlanName）发放/消费/回滚 | BR-SEPSCORE-38 |
| SepShopScoreChangeService | 积分变更流水查询 | BR-SEPSCORE-33 |
| SepShopScoreIncrChannelService | 积分计划（渠道）管理 | BR-SEPSCORE-20/22 |
| SepShopScoreUnionService | 联盟积分 | —（仅扫到入口，未逐行） |
| SepShopScorePrivateService | 私有积分 | —（仅扫到入口，未逐行） |
| SepTaskService | 任务型积分 | BR-SEPSCORE-32 |
| SepRiskRuleService / SepRiskUserService / SepRiskUserLimitService / SepRiskUserWhiteService | 风控规则/用户/自动到账限制/白名单 | BR-SEPSCORE-27~30 |
| SepScoreSceneConfigService / SepShopScoreSceneConfigService | 积分场景配置 | BR-SEPSCORE-19 |
| SepShopExchangeManageService | 兑换管理 | —（仅扫到入口） |

> 分层调用链：`Handler(api/handler) → DomainService(paas-core, ability 编排) → SPI Ext(paas-horz-standard / paas-vert-yt) → Adapter → 下游 sep-shop`。[arch-analysis §2]

## 积分发放主流程调用链（income，11 步能力链）

```
SepScoreService 发放入口（ScoreIncomeOperateHandler）
  → 渠道类型与场景判定（营销活动→营销发放；其余→积分计划发放）         [BR-SEPSCORE-19]
  → 入参校验（营销活动/其他渠道：scoreProductId+scorePlanId+scorePlanCode 三件套必填；
      消费返利：amount 必填且 >0）                                  [BR-SEPSCORE-17/18]
  → IncomeScoreDomainServiceImpl 编排 11 步能力链：
      ① 黑名单校验（通用 + 伊藤 YT 独立名单，命中空操作放行）          [BR-SEPSCORE-31]
      ② 防重幂等（业务类型+uuid+外部单号，Redis incrByEx>1 判重）     [BR-SEPSCORE-15/16]
      ③ 订单防重（同用户+同外部订单号只发一次）                       [BR-SEPSCORE-02]
      ④ 查积分计划 + 限额校验（DB 总限额 + Redis 日限额）             [BR-SEPSCORE-20/21/22]
      ⑤ 风控参数构建 → 风控规则（实发以风控返回 deliverScore 为准；
          ≤0 只记 0 积分流水做兑换门槛校验，不调下游）                [BR-SEPSCORE-03]
      ⑥ 分流：风控返回解冻时间非空 → 记冻结台账（不立即到账）；
          否则 → 委托下游店铺积分系统直发                            [BR-SEPSCORE-04/09]
      ⑦ 后置 → 失败补偿（下游失败且已标记 needRecordPoint 落"发放失败"补偿记录后抛异常）[BR-SEPSCORE-05]
      ⑧ finally 统一清理
  → 流水经消息队列异步落库 + 更新计划统计                            [BR-SEPSCORE-33/34]
```

**发放核心入参**（业务语言）：业务身份（业务类型/租户）+ 用户标识 + 外部订单号 + 幂等序列号（uuid）+ 渠道类型 + 积分计划（计划ID/编码/商品ID）+ 发放数额（消费返利场景另带金额 amount）。
**发放核心出参**：发放结果（成功/冻结/被风控改额/空操作）+ 实发积分数 + 流水标识。

## 积分消费主流程调用链（consume）

```
SepScoreService 消费入口 → ConsumeScoreDomainServiceImpl 编排：
  → 黑名单校验（命中返回空结果，不报错不扣减）                        [BR-SEPSCORE-06]
  → 防重 + 幂等查询（按外部单查到已存在流水则直接返回既有结果）         [BR-SEPSCORE-07]
  → 构造变更原因 → 风控
  → score>0 才扣减（≤0 为空操作，不扣不记流水）                      [BR-SEPSCORE-08]
  → 委托下游店铺积分系统执行扣减 → 记流水                            [BR-SEPSCORE-09]
```

**消费核心入参**：用户标识 + 外部订单号 + 幂等序列号 + 渠道类型 + 消费数额。
**消费核心出参**：消费结果（成功/幂等命中/空操作/黑名单空操作）+ 实扣数 + 流水标识。

## 逆向操作调用链（回滚 / 冻结回收 / 消费返还）

```
发放回滚（ScoreRollBackIncomeOperateHandler）：
  → 防重键校验（业务类型+uuid+外部单，uuid≤50）                     [BR-SEPSCORE-15]
  → 幂等：按 businessType+uuid+外部单查成功流水(状态2/5)则补结果直接返回 [BR-SEPSCORE-16]
  → 退款金额 amount ≤ 原消费金额校验（消费返利按规则部分退；其他/营销活动全额退）[BR-SEPSCORE-11]
  → 分流：带冻结记录 → 冻结积分回收（校验剩余≥待回滚，更新冻结台账剩余，
      清零则置冻结成功）；否则 → 委托下游发放回滚                      [BR-SEPSCORE-10/12]

消费回滚（ScoreRollBackConsumeOperateHandler）：
  → 仅"营销活动"或"其他"渠道支持，其余报错                          [BR-SEPSCORE-13]
  → 校验已消费过(CONSUME 成功流水存在)且未回滚过(CONSUME_ROLLBACK 不存在) [BR-SEPSCORE-14]
  → 委托下游执行消费返还
```

## 冻结 / 解冻调用链

```
冻结（发放时解冻时间非空）：SepScoreFreezeManagerImpl 先插冻结台账→插冻结流水(回写 freezeScoreId)，任一失败整体回滚 [BR-SEPSCORE-26]
解冻（到期）：UnfreezeScoreWorker 分布式锁(3分钟)+分页(20)游标扫描到期记录 → 逐条 unfreezeScore [BR-SEPSCORE-24]
  → 解冻事务三写：冻结记录置成功 + 插"解冻"流水 + 插"消费返利获得(发放)"流水 [BR-SEPSCORE-25]
```

## 跨系统接口

接收（作为被调方，spring-jsf-provider.xml）：
| 调用方 | 入口 | 场景 |
|--------|------|------|
| 伊藤 YT / 兑欧 DuiOu / 商羚等业务方 | SepScoreService | 店铺积分发放/消费/回滚/解冻 |
| 伊藤等外部方 | SepScoreOutService | 按计划名（scorePlanName）发放/消费/回滚 |
| 风控/场景/任务/计划管理后台 | SepRisk*/SepScoreSceneConfig*/SepTaskService/SepShopScoreIncrChannelService | 风控、场景配置、任务、计划管理 |

发起（作为调用方，spring-jsf-consumer.xml，已 file:line 核对）：
| 被调方 | 系统 | 场景 | 来源 |
|--------|------|------|------|
| SepShopScoreOperateService | sep-shop | **实际积分加减**（发放/消费/发放回滚/消费回滚）—— 本仓委托记账方 | consumer.xml:6；BR-SEPSCORE-09 |
| SepShopScoreOperateQueryService | sep-shop | 查用户总积分 / 积分明细列表 | consumer.xml:19；SepScoreOperateQueryServiceImpl.java:34-70；BR-SEPSCORE-35 |
| **BeanDeductRuleQueryJsfFacade** | **jpos-jingbean（京豆中台）** | **查每月积分限额 queryMonthQuota、查京豆抵扣规则 queryRuleDetailList**（⚠️ 休眠接线：唯一注入点 ScorePrivateQueryInfoHandler 未调用 MonthlyQuotaUtil，无活跃调用方）| consumer.xml:67；MonthlyQuotaUtil.java:47,78；BR-SEPSCORE-36 |
| **BeanDeductRuleEditJsfFacade** | **jpos-jingbean（京豆中台）** | **编辑京豆抵扣规则**（consumer 声明，带隐藏 token；⚠️ 休眠接线：注入于 ScorePrivateManagerImpl 但全仓无方法调用）| consumer.xml:73-78 |
| SepBusinessService / SepService | sep（基础） | 查业务身份标识 businessIdentity（区分租户/业务线） | consumer.xml:33-39；ScoreIncomeOperateHandler.java:95 |
| FrozenSupplierService | sep-external-api | 查积分中台冻结积分余额/明细 | consumer.xml:59 |
| ShopSafService / VenderBasicSafService | pop-vender-center | 查商家/商铺基本信息 | consumer.xml:42-51 |
| AdvertInfoService / ProductInfoService | material（投放平台） | 查广告组/商品组（任务型积分） | consumer.xml:11-16 |
| UserFollowJsfService | seckill | 关注组件（关注任务积分） | consumer.xml:82 |

> ⚠️ 京豆边界提示：本仓对京豆只发生「查月限额 / 查·编辑京豆抵扣规则」交互（jpos-jingbean），**不调用京豆发放/消费/过期账务，不增减京豆余额**。京豆抵扣规则查询固定 channelId=-1、ruleType=0、status=1（启用），调用失败抛运行时异常。[BR-SEPSCORE-36；MonthlyQuotaUtil.java:42-43,68-71]
