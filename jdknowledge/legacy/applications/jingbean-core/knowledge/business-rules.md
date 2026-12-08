# jingbean-core 业务规则（权威正文）

> 本文件为 jingbean-core BR 权威副本。domains/finance 只保留注册表/索引指向此处。
> 来源：源码 ~/jd-repos/jingbean-core 直接分析（codegraph + Read 全量复核，2026-06-29）。锚点用 ClassName.method（不写行号，行号会随代码漂移）。
> BR ID 前缀：BR-TCC（TCC框架）/BR-PAY（扣豆）/BR-RVS（回滚）/BR-RFD（退款）/BR-DCAL（抵扣计算）/BR-EXC（兑换）/BR-SHD（分库分表）。与现有 BR-INC/CSM/BAL/POP/ACT 不冲突。
> ⚠️ 抵扣 3 条原用 BR-DED 前缀，与同 finance 域的 bean-deduction-rule 应用（BR-DED-01~52，抵扣规则平台正主）命名空间冲突；本仓 3 条已改前缀为 BR-DCAL（抵扣计算执行/SKU 拆分），BR-DED 前缀归 bean-deduction-rule。
> 置信度：高=已读源码确认；中=据调用链/命名推断；待验证=未在本仓代码确认。

## 归属说明

- TCC 框架/扣豆/回滚/退款/抵扣/兑换主体逻辑均在 jingbean-core（统一支付新链路）。
- 共享库的余额/营销豆/流水**物理表结构与发放台账事务** SoT 仍归 marketingbeans；本仓在统一支付链路直接读写同库。豆种有效期/分桶机制权威见 domains/finance/bean-types.md。
- 抵扣计算的余额读取、积分兑换的发/扣豆，经 JSF 调 jifen-soa。

---

## TCC 分布式事务框架 — jingbean-core 主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-TCC-001 | 京豆扣/回滚/退款均走 TCC 两阶段：try 阶段（preparePay/prepareReverse/prepareRefund）在 `jingbean_prepare` 表插 PREPARE 记录并完成预占（扣豆 try 即真实扣账户余额、记在途借贷），confirm（commit）/cancel（rollback）二阶段按 tx_id+pin 捞所有 prepare 记录决议。try 入口强制校验 txId/actionId 非空，否则抛"缺少必要的事务信息"。 | AbstractTransactionService.doPrepare；TransactionCommenBean.doCommit/doRollback | 高 |
| BR-TCC-002 | 二阶段统一分发：commit/rollback 经 TransactionCommenBean 按 method_type（1发/2扣/3回滚/4退）从 SecondActionFactory 取对应处理器（按 Spring 容器内 SecondAction Bean 的 txMethodType 建映射）执行；每条记录用乐观锁改 tx_stage（更新失败即并发冲突抛"no acquire lock"回滚），全部成功才提交 DB 事务；UniqueException/REPEAT 视为成功。 | TransactionCommenBean.doSecondBusiness / lockJingBeanPrepare；SecondActionFactory.getSecondAction | 高 |
| BR-TCC-003 | 事务阶段一致性校验：同一 tx_id+pin 的多条 prepare 记录 tx_stage 必须一致（stage set size≠1=数据异常 SYSTEM_EXCEPTION）；当前 stage=PREPARE 正常决议；目标 stage==当前 stage 视为重复=REPEAT（幂等成功）；方向冲突（库里方向与本次不同）=SYSTEM_EXCEPTION。 | TransactionCommenBean.checkTxStage | 高 |
| BR-TCC-004 | 空回滚与悬挂防护：rollback 时若无 prepare 记录（空回滚），写 `EMPTY_ROLLBACK_FLAG` 缓存（2 小时=2*60*60s）并返回 REPEAT；后续 try（doPrepare）开头校验该标记，存在则拒绝（PARAMETERS_ILLEGAL，防 try 在 cancel 之后到达的悬挂）。 | TransactionCommenBean.checkTxStage；AbstractTransactionService.doPrepare | 高 |
| BR-TCC-005 | 二阶段方向语义按 method_type 各自实现 SecondAction.commitTx/rollbackTx：扣豆 commit=流水转可见+插营销豆异步任务、rollback=归还在途/加回余额/插 `_退回`+`_BACK` 不可见流水；退款 commit=doRefund 实际发豆/写逆向任务、rollback=cancelRefund 删除 charge_back_detail 预占；回滚（ROLLBACK method）只在 commit 阶段做实际逆向（doSingleRollback），rollback 阶段为空操作语义。 | ConsumeBeansService.commitTx/rollbackTx；RefundBeanService.commitTx/rollbackTx；RollbackBeanService.doSingleRollback | 高 |

---

## 统一支付扣豆（preparePay）— jingbean-core 主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PAY-001 | 统一支付扣豆为结算页专用定制接口：仅支持资产类型=京豆（JPOINT，否则抛"用户使用的资产非京豆类型"），金额按元×100 转为豆（分）；**强制不接收豆池参数**，豆池 callerId/businessId/key/orgId/topBusinessId/secondBusinessId 由本仓从 ConsumeBeanBusinessIdConfig 内置注入；SN 固定拼 `pin_bizOrderId`，businessBill1=主站单号、businessBill2=`trade_sdk`，最终交易号=callerId_businessId_sn。 | AssetTradePayServiceImpl.convertParam | 高 |
| BR-PAY-002 | 扣豆顺序双策略（门控 DUCC 开关 `yearEndExpireStop` + 是否命中年底特定日期 dateRanges）：①开关关 且 命中年底日期 → "先过期先扣"：当年营销豆 → 年底过期普通豆（取 JposExpireRpcService.queryCommonPointsExpire 与普通豆余额的较小值）→ 明年营销豆 → 剩余普通豆（四层兜底）；②其余情况 → "先营销后普通"：当年营销豆 → 明年营销豆 → 普通豆（三层）。营销豆按当年/明年分桶（calcYearIndex=过期年份%5）。 | ConsumeBeansService.doPrepareBusiness | 高 |
| BR-PAY-003 | 扣豆幂等：以 `CONSUME_PREFIX+pin+_+(callerId_businessId_sn)` 缓存防重，命中返回 REPEAT 并带出原扣减的普通豆/营销豆数（缓存值 `普通,营销`）；DB 层另插交易防重码（transactioncode 表），唯一冲突（UniqueException）时回查 DB 扣减金额并抛 SYSTEM_EXCEPTION。余额校验含"账户余额+同事务在途发豆（同 txId 的 INCOME prepare 的 waitBalance）"合并计算，总可用<请求扣豆则拒绝（AWARD_JING_BEAN_NOT_ENOUGH）；账户不存在亦报余额不足。 | ConsumeBeansService.checkUnique / doPrepareBusiness | 高 |
| BR-PAY-004 | 同事务借贷关系：同一 tx 内若先有发豆（INCOME prepare 的 waitBalance），扣豆优先消耗"在途发豆"再扣用户账户表（fromDB=total−fromTx），挪用关系按 actionId 记入 biz_data（TxPrepareBeanChange/TxPrepareBeanUserChange）；扣账户余额用乐观锁（WHERE 余额≥扣减值），扣后检测为负（detectBalanceFailed）则回滚拒绝（AWARD_JING_BEAN_NOT_ENOUGH）。try 插不可见流水（user_visible=0），commit 改可见（=1）并插营销豆异步明细任务；rollback 按记录归还在途发豆+加回账户余额+插一条"_退回/_BACK"不可见退回流水。 | ConsumeBeansService.doPrepareBusiness / commitTx / rollbackTx | 高 |
| BR-PAY-005 | 扣豆 try 前置四闸（checkParam，任一不过即拒绝，全为 AND 串联无优先级栈）：①必填+签名校验（assertSignture 按 callerId_businessId_pin_key 校验 MD5 签名）；②站点校验 PointsTypeToSiteEnum 映射须==京东（JD_COM），否则 POINTS_TYPE_INVALID；③黑名单——仅当 DUCC `blackPinSwitch` 开时，pin 命中 `blackPinList`（逗号分隔）则拒绝；④活动校验——按 businessId 查 ActivityRule：不存在=ACTIVITY_INVALID、状态非 ONGOING=ACTIVITY_STATUS_INVALID、当前时间不在 startDate~endDate=ACTIVITY_TIME_INVALID，通过后从规则表回填一/二级业务ID。 | ConsumeBeansService.checkParam / checkBlackUser / checkActivity | 高 |

---

## 统一支付回滚（prepareReverse）— jingbean-core 主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-RVS-001 | 回滚按原订单逐笔逆向：按 pin+businessBill1(订单号) 查原交易明细（过滤本豆池 businessId/beanPoolId），按交易号排序后逐条回滚；回滚交易号=原交易号+`_BACK` 防重（按顺序插防重码，重复抛 REPEAT）；幂等以 `ROLLBACK_PREFIX+pin+_+orderId` 缓存。回滚普通豆数=Σ(amount−marketingAmount)，营销豆数=ΣmarketingAmount；prepare 记录 require/wait 均记为负值。 | RollbackBeanService.doPrepareBusiness / calcRollbackTranscode | 高 |
| BR-RVS-002 | 回滚按原明细的 marketing_amount 三向分派（commit 阶段 doSingleRollback）：①marketingAmount>0（营销豆发放回滚）→ 批次置作废（bean_state=4 CANCEL、balance=0）、扣回账户当年营销豆、插 ROLLBACK 明细；②marketingAmount<0（营销豆消费回滚）→ 加回普通豆部分（commonAmount>0 时）+ 插营销豆消费回滚异步任务（marketing_rollback_consume_task）；③marketingAmount=0（普通豆）→ 发放回滚做减、扣除回滚做加（按 amount 正负判 incomeConsumeFlag）。 | RollbackBeanService.doSingleRollback / doMarketingBeanIncomeRollBack / doMarketingBeanConsumeRollBack / doCommonBeanRollback | 高 |
| BR-RVS-003 | 营销豆发放回滚前置校验（全满足才回滚，否则拒绝）：用户营销豆可用批次汇总额==账户营销豆分桶总额（marketingBeanAmountCheck，刚好用完时两边均为 0 亦通过）；批次明细/批次非空（否则 NO_TRANSACTION_BEFORE_ROLLBACK）；批次状态=NOT_USED 且 discount==balance（完全未动用）且 endTime≥now（未过期），任一不满足抛 RETRY_LAST_TRANS / ROLLBACK_BEAN_USED_OR_EXPIRED。 | RollbackBeanService.checkMarketingBean / marketingBeanAmountCheck | 高 |

---

## 统一支付退款（prepareRefund）— jingbean-core 主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-RFD-001 | 退款入参强校验：pin/uniformBizInfo 非空、buId 限京东（BU.JD_COM）、子单号必为数字、请求号非空、资产=京豆（JPOINT）、子资产限普通豆或营销豆（JPOINT_general/JPOINT_market，过滤后非空）；每笔原退金额>0；转移金额 0≤transfer≤原退、转移>0 时必传关联单号（relationBizId 数字）。金额按元×100 转分，原退数=退款数+转移数（reverseAmount 含转移）。 | AssetTradePayServiceImpl.checkRefundParam / convertRefundParam | 高 |
| BR-RFD-002 | 退款先经交易中台由子单号查父单号（OrderRelationService.getRelatedOrderTreeById，查不到 PARENT_ORDER_NO_NOT_EXIST 拒绝）；按 pin+父单查原扣豆流水：无原流水时——转移场景拒绝（NO_TRANSACTION_BEFORE_ROLLBACK），全退场景直接发豆放行；有原流水时校验退款数≤原扣数、营销豆退款数≤原扣营销豆数（超额 REFUND_EXCEED），营销豆退款额外校验消费明细总额一致+豆池 isMarketing==1。 | RefundServiceImpl.prepareRefund / checkMarketingBeanDetail；OrderRelationRpcServiceImpl.queryParentOrderNo | 高 |
| BR-RFD-003 | 退款防并发与防重（try 阶段）：父单维度分布式锁（`CACHE_JINGBEAN_REFUND_DISTRIBUTED_LOCK+pin+父单`，setNX 10s，未获锁抛 SYSTEM_EXCEPTION）；按"子单+退款请求号+refundType"组成的 transactionCode 在 charge_back_detail 查重（重复 REPEAT）；超发校验=本次请求数(reverseGeneral+reverseMarketing) > (原扣数−同父单累计已退数 retiredAmount) 则 REFUND_EXCEED；通过后事务内插 charge_back_detail + jingbean_prepare(REFUND)。 | RefundServiceImpl.doPrepareBusiness / isRefundOversold | 高 |
| BR-RFD-004 | 退款 commit 分资产处理（doRefund）：普通豆退款>0 → 经 incomeService.income 直接发普通豆（成功或 REPEAT 才放行，否则 SYSTEM_EXCEPTION）；营销豆 reverseAmount>0 → 写 refund_task 营销豆逆向任务异步处理；有转移（transferAmount>0）→ 插旧单退回流水 + 合并插一笔新单扣减流水。退款 rollback（cancelRefund）删除 charge_back_detail 预占明细。 | RefundServiceImpl.doRefund / cancelRefund | 高 |
| BR-RFD-005 | 营销豆退款 Work 任务（refundTaskHandle）分批处理：父单分布式锁（`CACHE_JINGBEAN_CHARGE_BACK_DISTRIBUTED_LOCK`，10s，未获锁返回 false 待重试）；无 charge_back 记录或无原流水→defaultProcess 按真实退回数直接发豆；首次退还（chargeAmount+expiredAmount=0）校验超发，超发发 MAXIMUM_NUMBER_EXCEEDED 并删任务；降级开关 isChargeBackDowngradeSwitch 开→按真实退回数直接发豆不算过期；正常分批 repeatedlyNormalProcess 按未退批次 endTime 判过期（计 bean_expired_detail），乐观锁（oldChargeAmount/oldExpiredAmount）更新 task 直至 needAmount=0 由 lastIncomeRefundProcess 最后发豆；发豆时若用户营销豆条数达上限（maximumNumberExceeded）或请求量<chargeBackBeanAmountThreshold 则改发普通豆；各终态发退款结果 MQ。 | RefundTaskServiceImpl.refundTaskHandle / defaultProcess / repeatedlyNormalProcess / lastIncomeRefundProcess / isLimitThreshold | 高 |
| BR-RFD-006 | 退款 try 豆池参数校验（SecondAction 框架侧，与 BR-RFD-001 SPI 侧互补）：逐条校验 RefundBusinessBo 的 callerId/businessId/key/topBusinessId/secondBusinessId/orgId(>0)/transactionCode/signature 非空且 reverseAmount>0；按 callerId_businessId_pin_key 校验 MD5 签名；按 businessId 校验对应活动规则存在（activityRule 非空）。 | RefundBeanService.checkParam | 高 |
| BR-RFD-007 | 退款超发风险监控（告警子系统，辅助步骤）：仅在该笔任务首次退还（chargeAmount+expiredAmount=0）且 DUCC 开关 isSendRiskMonitorMqStop 关闭时上报财务台账监控 MQ；阈值判定=本次请求数 − 还需退还营销豆数(needReturnMarketingAmount)，差值>0 标 warningFlag 置监控结果 ABNORMAL（携 info/riskLevel/tracker/department 来自 DUCC riskMonitorInfoMap 的 marketingbean_chargeBack 配置），否则置 NORMAL；来源=京豆、业务流=退款、场景=京豆等额订单回滚。 | RefundTaskServiceImpl.sendRiskMonitor | 高 |

---

## 京豆抵扣规则计算 + SKU 拆分（deductionRuleCalcAndSplit）— jingbean-core 主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-DCAL-001 | 抵扣计算入参强校验：siteId/pin/订单金额/京享值/用户属性标(定长 USER_INFO_FLAG_LENGTH)/SKU 列表/调用方 domain 非空；拆分京豆数若传须>0。无感换货场景（extMap 含 CHANGE_ORDER 标）额外校验旧单信息：原豆==原普通豆+原营销豆，三者均≥0，否则"旧单信息不正确"/"原单用豆数小于0"。 | JingBeanDeductionFacadeImpl.checkParam / checkChangeOrderInfo | 高 |
| BR-DCAL-002 | 抵扣计算流程：先经 jifen-soa（JingbeanBaseService.balanceBeans）查用户京豆余额（查询失败 BEAN_BALANCE_BREAKDOWN；**负账号允许，不卡控直接转移**）；按规则表达式 + 用户标/京享值匹配规则，算汇率 exchangeRate、抵扣类型（DeductionTypeEnums：0=最高比例抵扣 MAXIMUM_PERCENTAGE_DEDUCTION / 1=最低实付抵扣 MINIMUM_PAID_DEDUCTION）、上限 upperLimit/下限 lowerLimit/可用订单金额 usableOrderAmount；upperLimit<lowerLimit 时该 SKU/单不可用。 | BeanDeductionRuleService.deductionRuleCalcAndSplit；BeanDeductionRuleBaseService.getUserMarkAndEnjoyValuesRuleProcess / calcUpperLimit | 高 |
| BR-DCAL-003 | SKU 维度拆分门控：**仅当站点 tradeMasterDeductionMode（结算页入参，1整单/2部分）与京豆 deductionMode 均=2（DEDUCTION_MODE_TWO 部分抵扣）时**才按 SKU 维度计算与拆分，否则按整单维度（deductionMode 默认=1）；按 SKU 拆分经 OCS（OcsCalculationService），输出每 SKU 的京豆金额（普通豆/营销豆分项 normalJingBeanAmount/marketJingBeanAmount）。 | BeanDeductionRuleBaseService.getDeductionMode；JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit | 高 |

---

## 积分兑换京豆（transToJingbean）— jingbean-core 主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-EXC-001 | 兑换参数防篡改校验：transactionCode/源积分类型/pin/源积分数(非0)/汇率/目标京豆数/调用方 domain 非空；汇率必须==DUCC（getTransJingbeanRate）按源积分类型配置的汇率；目标京豆数必须==ceil(源积分/汇率)（向上取整，否则"targetJingbeanNum 计算有误"拒绝）。 | JingBeanTransFacadeImpl.checkParam | 高 |
| BR-EXC-002 | 兑换防刷三闸（checkAmount，经 jifen-soa 查源积分余额）：①余额=0 时禁止把负积分转京豆（防白嫖循环刷豆）；②余额<0（负账户）时申请数必须==账户余额（一次性全额）；③余额>0 时——正积分禁止"进位转移"（余额够时不允许按 1:N 多次小额转换放大京豆）、禁止转负积分/0 积分。 | JingBeanTransFacadeImpl.checkAmount | 高 |
| BR-EXC-003 | 兑换幂等与三向分支：按 transactionCode+源类型+pin 查 points_trans_log（多条=数据错误 ILLEGAL；幂等请求数量/汇率被改=ILLEGAL），已成功直接返回成功，WAITING/可重试失败则置 WAITING 重试，无记录则新插 WAITING。按目标京豆数分支：=0（-1源积分换0豆）仅补发源积分；<0（负账户）先强扣京豆再发源积分；>0（存量转）先扣源积分再发京豆。任一子步失败置对应失败状态（INCOME_FAIL/CONSMUME_FAIL/SYSTME_FAIL，可由 queryFailTansLog 捞回重试）。 | JingBeanTransFacadeImpl.transToJingbean / queryFailTansLog | 高 |

---

## 分库分表路由 — jingbean-core 基础设施

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SHD-001 | 按用户 pin 哈希路由多库多表：hashValue=abs(pin.hashCode())，dbIndex=(hash%(库数×表数))/表数，tableIndex=hash%表数+1（库数=dataSourceKeys.size，表数=tableNumber）；所有 SPI/兑换写前先 doRoute(pin) 手动路由（或经 @DoRoute 注解切面），线程结束清理 ThreadLocal（clearDbKey/clearTableIndex）；支持主从读写分离（只读路由器 JingBeanReadOnlyDBRouterNewImpl）与兑换失败查询的显式 dbIndex/tableIndex 路由。 | JingBeanDBRouterNewImpl.doRoute；TransactionCommenBean.doCommit/doRollback；JingBeanTransFacadeImpl.queryFailTansLog | 高 |

---

## 未覆盖/待确认

- `JingBeanGatewayFacade`（余额/流水/过期/送豆订单/待评价查询）在本仓仅有接口定义，未发现实现类（grep `implements JingBeanGatewayFacade` 无命中）——实现可能在调用方 color/portlet 层或另仓，本仓不持有查询业务逻辑。
- `AssetTradeRechargeServiceImpl`（充值 SPI）全部 4 个方法 return null，为占位未实现，不构成业务规则。
- `IncomeBeanService`（TCC method_type=1 发豆 try 处理器）checkParam/doPrepareBusiness 均为空体/return null，发豆主体逻辑不在本仓——本仓发豆经 incomeService.income 委托 jifen-soa（退款 commit 普通豆补发即走此路径）；BR-TCC-002 中 method_type=1 在本仓为占位映射，实义不在 jingbean-core。
- 抵扣规则表达式的具体匹配/计算细节（BeanDeductionRuleBaseService 规则引擎全量 1438 行）只复核到主干（deductionMode 门控、upperLimit/lowerLimit、deductionType），规则表达式语法与边界条件未逐行验证，置信度中。
- 退款 commit 转移流水的旧/新单具体流水类型标记（TRANSFER_ORIGIN/TRANSFER_TARGET 等枚举）未在本轮逐字坐实，仅确认"旧单退回+新单合并扣减"两步成立，待验证。
