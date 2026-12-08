# point-shop-sep-score 业务规则（权威正文）

> 本文件为 BR 权威副本（applications 代码真相层）。来源：~/jd-repos/point-shop-sep-score 源码逐行核对（2026-06-29 全量重核：33 条全部对码、4 条补全，新增 5 条遗漏行为）。
> BR ID 前缀 `BR-SEPSCORE-`（SEP 店铺积分操作中台专属，区别于 jd-sep 的 BR-SEP-）。锚点列只写 ClassName.method（不写行号，行号会随代码漂移）。
> 技术名仅作内部源码引用，PRD 输出遵循全文业务语言。
> ⚠️ 本仓是京豆**消费方**：管理对象为店铺积分（shop score）而非京豆；下列规则除 BR-SEPSCORE-36 外均为店铺积分自身规则，与京豆余额/发放/过期无关。

## 归属说明

- **店铺积分自身规则（发放/消费/逆向/冻结/限额/风控/记账）→ 本仓权威**：本仓是这些规则的 SoT。
- **店铺积分余额加减 → 委托下游 sep-shop**：BR-SEPSCORE-09/35 记录"委托"事实，余额台账真相在 sep-shop。
- **京豆抵扣规则 / 京豆月限额 → 京豆中台 jpos-jingbean 为真源**：BR-SEPSCORE-36 记录本仓"如何查"，运行态真相在京豆侧。

---

## 发放（Income）— 本仓主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-01 | 发放走固定能力链：黑名单→防重/幂等→订单防重→查计划→风控参数构建→风控规则；任一前置校验非 SUCCESS 即中断返回；风控通过后分流冻结 or 直发，下游失败时落补偿、finally 必清理。 | IncomeScoreDomainServiceImpl.process | 高 |
| BR-SEPSCORE-02 | 同一用户 + 同一外部订单号只允许发放一次（订单维度防重，前置校验非成功直接返回结果）。 | IncomeScoreDomainServiceImpl.process（orderCheckAbility） | 高 |
| BR-SEPSCORE-03 | 发放命中风控规则后，实发积分以风控返回的 deliverScore 为准（可被风控改写）；deliverScore≤0（operateScore≤0）时只走后置能力记 0 积分流水做兑换门槛校验，不调下游。 | IncomeScoreDomainServiceImpl.process（postProcessAbility） | 高 |
| BR-SEPSCORE-04 | 发放时若风控返回的解冻时间(unfreezeTime)非空 → 走冻结台账（不立即到账）；否则直接发放并标记 needRecordPoint=true。 | IncomeScoreDomainServiceImpl.process（scoreFreezeAbility） | 高 |
| BR-SEPSCORE-05 | 发放调用下游异常且已标记 needRecordPoint 时，落「发放失败」补偿记录后再抛异常；finally 必执行清理能力。 | IncomeScoreDomainServiceImpl.process（scoreSaveFailAbility/scoreCleanAbility） | 高 |
| BR-SEPSCORE-17 | 消费返利发放时金额(amount)必填且 >0，否则报「金额不能为空或者零」。 | ScoreIncomeOperateHandler.checkParam | 高 |
| BR-SEPSCORE-18 | 营销活动/其他渠道发放与回滚时，scoreProductId+scorePlanId+scorePlanCode 三者必填。 | ScoreIncomeOperateHandler.checkParam；ScoreRollBackIncomeOperateHandler.checkParam | 高 |
| BR-SEPSCORE-19 | 渠道类型决定积分场景：营销活动 → 营销发放(3)/营销扣减(4)；其余 → 积分计划发放(5)/扣减(6)。 | ScoreIncomeOperateHandler.doProcess；ScoreRollBackConsumeOperateHandler.doProcess | 高 |
| BR-SEPSCORE-32 | 渠道是否需配置奖励规则：除「营销活动(2)」「其他(3)」外的渠道（消费返利1/浏览4/加购5/预约6/关注7/品牌入会8/商羚浏览10/商羚评论11/关注频道12）均需绑定奖励规则(PrizeRule)。 | ScoreChannelTypeEnum.isDisPoseRule | 高 |
| BR-SEPSCORE-38 | 外部按计划名接口：按 scorePlanName 解析渠道，命中 0 条或 >1 条报「scorePlanName 参数传递不正确」，否则填 planId/code/type 复用主 ScoreIncomeOperateHandler；可选回查用户总积分。逆向/消费亦有按计划名 Handler（ScoreOutConsume/RollBackConsume/RollBackIncome ByPlanNameHandler）。 | ScoreOutIncomeByPlanNameHandler.buildRequest/doProcess | 高 |
| ➕BR-SEPSCORE-39 | 按计划名发放时若带 scoreDecimal（伊藤小数积分），向上取整(Math.ceil)为整数 score；负数 score 报参数错。 | ScoreOutIncomeByPlanNameHandler.checkParam | 高 |

## 消费（Consume）— 本仓主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-06 | 消费先黑名单校验，命中黑名单返回空结果（不报错、不扣减）。 | ConsumeScoreDomainServiceImpl.consume（consumeScoreBlackUserCheckAbility） | 高 |
| BR-SEPSCORE-07 | 消费幂等：按外部单查到已存在流水则直接返回既有结果，不重复扣减。 | ConsumeScoreDomainServiceImpl.consume（consumeScoreChangeQueryAbility） | 高 |
| BR-SEPSCORE-08 | 消费 score≤0 为空操作（伊藤要求 0 积分不扣不记流水，changeId 返回 null）。 | ConsumeScoreDomainServiceImpl.consume | 高 |
| ➕BR-SEPSCORE-43 | 消费入口仅支持营销活动(2)/其他(3)渠道，其余报「消费仅支持营销活动和其他」；负数 score 报参数错；uuid 长度上限 50；营销活动场景→营销扣减(4)，否则→积分计划扣减(6)。 | ScoreConsumeOperateHandler.checkParam/doProcess | 高 |

## 委托下游记账（Delegation）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-09 | 实际积分加减不在本仓记账，委托下游店铺积分系统(sep-shop)：发放 incomeScore、消费 consumeScore、发放回滚 incomeRollBackScore、消费回滚 consumeRollBackScore；下游成功后本仓再写流水。 | IncomeScoreSaveServiceImpl.save；ScoreRollBackIncomeOperateHandler.doProcess；ScoreRollBackConsumeOperateHandler.doProcess | 高 |
| BR-SEPSCORE-35 | 本仓不持有积分余额：用户总积分(getUserScore)与明细(getScoreDetailList)透传下游店铺积分系统(SepShopScoreOperateQueryService)，下游不成功返回 null。 | SepScoreOperateQueryServiceImpl.getUserScore/getScoreDetailList | 高 |

## 逆向操作（回滚 / 冻结回收 / 消费返还）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-10 | 三种逆向语义并存且区分记账：①发放回滚(DELIVER_ROLLBACK=3，逆向扣回) ②冻结积分回收(FREEZE_SCORE_RETURN=8，扣冻结余额) ③消费回滚(CONSUME_ROLLBACK=4，返还)。发放回滚目标按原发放流水是否带 freezeScoreId 区分走哪条。 | ScoreChangeTypeEnum；ScoreRollBackIncomeOperateHandler.buildScoreChangeParam | 高 |
| BR-SEPSCORE-11 | 消费返利发放回滚：退款金额 amount 不得大于原消费金额(amount)，超出报「退款金额大于消费金额」；消费返利按规则部分退，其他/营销活动全额退。 | ScoreRollBackIncomeOperateHandler.doProcess/checkScoreRule | 高 |
| BR-SEPSCORE-12 | 发放回滚遇冻结积分：Assert 校验冻结剩余 leftNum≥待回滚数且 leftAmount≥待回滚金额，更新冻结台账剩余；剩余清零(leftNum==needRollback)则置状态为发放成功(SUCCESS)。 | ScoreRollBackIncomeOperateHandler.doProcess | 高 |
| BR-SEPSCORE-13 | 消费回滚仅支持「营销活动」或「其他」两种渠道类型，其余渠道报「消费回滚仅支持营销活动或者其他」。 | ScoreRollBackConsumeOperateHandler.checkParam | 高 |
| BR-SEPSCORE-14 | 消费回滚需已消费过(CONSUME 成功流水存在，否则报错)且未回滚过(CONSUME_ROLLBACK 成功流水不存在，已存在则幂等返回既有结果)。 | ScoreRollBackConsumeOperateHandler.doProcess | 高 |
| ➕BR-SEPSCORE-40 | 发放回滚选取原发放流水：查同 businessType+pin+外部单的成功流水，**发放(DELIVER)优先于冻结(SCORE_FREEZE)**，二者都在说明已解冻按正常积分回滚；都无则报「发放记录不存在」。此为有限优先选取，非可叠加。 | ScoreRollBackIncomeOperateHandler.doProcess | 高 |

> ⚠️ 逆向语义辨别（CN5 类比）：本仓三逆向语义均为**店铺积分**域内行为（回滚=逆向扣回原发放 / 冻结回收=扣冻结中余额 / 消费回滚=返还已扣），与京豆域的「回滚 vs 逆向退豆 vs 过期」是不同体系。本仓无"按有效期补偿新发"语义（店铺积分不在本仓记有效期）。

## 幂等与防重（Idempotency）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-15 | 所有积分操作统一防重键 = 业务类型 + uuid + 外部单号，Redis incrByEx>1 即判重复报「积分操作重复」；uuid 长度上限 50。 | ScoreRollBackIncomeOperateHandler.checkScoreChangeRepeat；ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat | 高 |
| BR-SEPSCORE-16 | 幂等判定：按 businessType+uuid+外部单查流水且状态成功(2 或 5，checkSuccess)则补充结果直接返回，不重复执行。 | ScoreChangeStateEnum.checkSuccess；ScoreRollBackIncomeOperateHandler.doProcess | 高 |

## 冻结 / 解冻（Freeze）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-23 | 冻结状态机三态：冻结中(1) → 发放成功(2)/发放失败(3)；冻结台账记 totalNum/leftNum/totalAmount/leftAmount 支持部分回收。 | FreezeScoreStatusEnum；ScoreIncomeOperateHandler.buildScoreFreeze | 高 |
| BR-SEPSCORE-24 | 解冻 Worker 用分布式锁(3 分钟，set NX)抢占，他实例直接返回；分页(20)按 minId 游标全量扫一遍，单条失败仅记日志不影响其余，结束释放锁。 | UnfreezeScoreWorker.doWorker/batchDoWork | 高 |
| BR-SEPSCORE-25 | 解冻事务原子三写：①冻结记录置 SUCCESS ②插「解冻」流水(SCORE_UNFREEZE=9，uuid=UNFREEZE_外部单) ③插「消费返利获得」发放流水(DELIVER=1，uuid=SEND_外部单)；以 leftNum/leftAmount 为发放量；Assert 校验该冻结唯一一条成功冻结流水。 | SepScoreFreezeManagerImpl.unfreezeScore | 高 |
| BR-SEPSCORE-26 | 冻结记账事务：先插冻结台账再插冻结流水(SCORE_FREEZE=7)并回写 freezeScoreId，任一失败整体回滚。 | SepScoreFreezeManagerImpl.freezeScore | 高 |
| BR-SEPSCORE-37 | datawallet 业务类型(DUCC 配置 isDatawalletBusinessType)冻结/回滚走 DataWalletService（先本地台账+流水，再同步调下游 incomeScore/incomeRollBackScore，下游失败抛异常整体回滚），其余走通用 SepScoreFreezeManager。 | IncomeScoreFreezeServiceImpl.freeze；DataWalletServiceImpl.freezeScore/rollBackFrozenScore | 高 |

## 限额管控（Quota）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-20 | 计划日发放限额 + 计划总发放限额双重管控：DB 校验总限额（实际发放>总限额抛异常），Redis incrByEx 校验日限额，超日限额回退增量并报「超过日限额」。 | ScoreStaPlanManagerImpl.updatePlanScoreById | 高 |
| BR-SEPSCORE-21 | 计划累计发放缓存用 Lua 原子脚本：incrBy 后若超总限额则 incrBy 回滚并返回 0（失败抛「已超积分计划总限额」）；带过期则同步 expire。 | ScoreStaPlanManagerImpl.UpdateCacheAndCheckWithLua | 高 |
| BR-SEPSCORE-22 | 计划缓存过期时间按计划有效期类型计算：自定义时间类型(CUSTOM_TIME=2)按 (now→termEnd) 天数向上取整秒数；已过期(<0)报「渠道已过期」。 | ScoreStaPlanManagerImpl.updateCache | 高 |

## 风控（Risk）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-27 | 用户风险四级：正常(0)/疑似风险(1)/确认风险(2)/白名单(-1)；订单风险三级：允许兑入(0)/允许兑入需延迟(1)/禁止兑入(2)。 | RiskLevelUserEnum；RiskLevelOrderEnum | 高 |
| BR-SEPSCORE-28 | 风控订单仅当状态=延迟(DELAY=1)才挂审批：查/建用户审批记录(无则建 PENDING，>1 条报错)并插订单审批记录；禁止兑入(2)直接拦截无须审批。 | RiskOrderManagerImpl.addRiskOrder/getOrAddRiskUserHistory | 高 |
| BR-SEPSCORE-29 | 用户审批为风险(RISK)时自动加入黑名单：兑入控制=禁用、获取控制=不可获取。 | RiskUserManagerImpl.approveRiskUser/addScoreBlack | 高 |
| BR-SEPSCORE-30 | 延迟到账订单有「自动到账」兜底：按业务类型查 riskUserLimit(autoSuccess/autoSuccessUnit，至多一条)，到期定时任务将 PENDING 转 OVERTIME 并置风险等级正常。 | RiskOrderManagerImpl.addRiskOrderHistory；RiskUserManagerImpl.autoRiskUserNormal | 高 |
| BR-SEPSCORE-31 | 伊藤 YT 黑名单用户命中后不抛业务异常，返回 BLACK_USER 错误码（上层视为空操作放行），名单来源为 DUCC 配置(isYtBlackUserPin)。 | IncomeScoreBlackUserCheckYtImpl.check | 高 |

## 异步记账 / 流水查询（Ledger / MQ / ES）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-33 | 流水落库有双路径，由 DUCC 配置 isSaveScorePlanAndUserScoreAsync 切换：异步=先校限额→发 MQ(score.change.topic)→消费侧落 se_score_change（按流水 id 去重幂等）；同步=直接 DB 写流水+更新计划统计+（开关）写旧表。两路径均做总/日限额校验，超限抛异常。 | ScoreChangeManagerImpl.saveScoreChange；ScoreChangeConsumerHandler.consumeMessage | 高 |
| BR-SEPSCORE-34 | 计划统计表方向归类：发放/手动发放/消费回滚/冻结 计入「已发放」(planDeliverScore)，消费/手动扣减/发放回滚/冻结回收 计入「已消费」(planConsumeScore)。 | ScoreChangeConsumerHandler.modifyScoreStaPlan | 高 |
| ➕BR-SEPSCORE-41 | 流水/统计查询双源：DUCC 开关 isScoreChangeFromEsSwitch 开则从 ES 查（按 id 或 sourceGroup+外部单），关则从 DB mapper 查，结果转同一模型。 | ScoreChangeServiceImpl.findByIdOrOutId/findByOutIdAndGroup | 高 |
| ➕BR-SEPSCORE-42 | 旧表 se_score_user 写入由 DUCC 开关 isSepScoreUseSeUserScoreTable 控制（灰度关闭、待删）；按 scoreId+pin+businessType 不存在才插，插失败仅记日志不回滚主事务。 | ScoreChangeConsumerHandler.saveScoreUser；ScoreChangeManagerImpl.saveScoreChange | 高 |

## 京豆中台交互（Jingbean，本仓为消费方）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEPSCORE-36 | 京豆每月限额查询固定 channelId=-1；京豆抵扣规则查询固定 channelId=-1、ruleType=0、status=1（启用，参数标 todo 待补），调用失败抛运行时异常。**只读月限额 + 查抵扣规则，不增减京豆余额。** ⚠️ **休眠接线**（已对码确认）：MonthlyQuotaUtil 仅注入于 ScorePrivateQueryInfoHandler 但全仓无调用；编辑抵扣规则接口仅注入于 ScorePrivateManagerImpl 也无调用。即京豆查询/编辑均为字段注入未行使，启用前需补调用链与降级。 | MonthlyQuotaUtil.queryMonthlyQuota/queryBeanDeductRuleDetailList；ScorePrivateQueryInfoHandler；ScorePrivateManagerImpl | 高 |

> ⚠️ 京豆边界（提请 PM/产研确认）：京豆抵扣规则接口涉及的是「京豆在 SEP 积分兑换中的抵扣规则配置」，与京豆余额/发放/过期是不同对象。是否纳入京豆知识库「抵扣/兑换」边界，建议作为 `[产品]` 追问由 PM 拍板。
