# marketingbeans 业务规则（权威正文）

> 本文件为 BR 权威副本，全部对照 ~/jd-repos/marketingbeans 源码验证。锚点列写 ClassName.method（不写行号，行号会随代码漂移）。
> 来源：core/balance.md（BR-BAL）+ core/income.md（台账发放事务段 BR-INC）+ core/consume.md（扣减/回滚/冲销/CN5 BR-CSM）。

## 归属说明（按矩阵 §2）

- core/balance.md：全部表结构+分桶+余额+过期 → marketingbeans（BR-BAL-001~015）。
- core/income.md 台账事务段：豆池超发/条数上限/有效期/DB 升级补偿 → marketingbeans（BR-INC-006/007/008/012）。
- core/consume.md：实际扣减、回滚、冲销、逆向退豆、CN5 → marketingbeans（除 BR-CSM-001/015 主体归 jifen-soa，逆向过期查询底层 015 在此）。

---

## 发放台账事务（Income，marketingbeans 侧）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-INC-006 | 营销豆豆池超发校验仅在「全局开关 forcebalance=='1' 且豆池为有界豆池(PoolManage==1 且 ForceBalance==1)」时生效，任一不满足直接放行不校验。生效时：先 isExceedPool 查缓存余额（受独立开关 isIncomeQueryPoolBalance 控制可降级跳过）→ 缓存原子扣减 decrby → 两种失败处理不同：①decRt<0（超发）→ incrby 加回 + 发豆池比对 MQ + 拒 EXCEED_POOL_BALANCE；②decRt==null（缓存异常）→ 不加回 + 发 MQ + 拒 DECR_POOL_BALANCE_CACHE_ERROR。豆池比对 MQ 同一 businessId 10 秒内只发一次（Redis TTL 去重）。 | IncomeServiceImpl.income / isCheckExceed / isExceedPool / decrPoolBalanceCache / sendPoolCompareMessage | 高[代码验证] |
| BR-INC-007 | 营销豆条数达上限切换关联豆池：maximumNumberExceeded 命中后，若有关联豆池(relationBeanPoolId>0)切换至该池并按其实际类型(isMarketingPool)发放（不强制普通豆），无关联池拒 MAXIMUM_NUMBER_EXCEEDED；全局配置 maximumNumber==0 时不校验条数直接放行。 | IncomeServiceImpl.income / MarketingQueryServiceImpl.maximumNumberExceeded | 高[代码验证] |
| BR-INC-008 | 营销豆有效期 = 发放日 + 豆池配置 marketingEffectiveDays（addDayLastSecond 精确到当天最后一秒）；普通豆豆池有效期 = getNextYear（次年底）。 | IncomeServiceImpl.setExpireDateAndAmount | 高[代码验证] |
| BR-INC-012 | DB 分片升级补偿：全局开关 isUpdateDb 开 + 用户 pin hash 落升级中分片或白名单时，发 compensateSendBean MQ 代替写库、立即返回成功；发 MQ 异常则加回豆池缓存返回系统异常。完全绕过正常发放事务。 | IncomeServiceImpl.income | 高[代码验证] |
| BR-INC-013 ➕ | 发放事务：交易号防重(insertTransactionCode 唯一约束→REPEAT 并加回缓存)→营销豆池插主表+明细(operate_type=1)→负账户(普通豆余额<0)插抵扣任务→addCustomerBalance 更新余额，失败则 insertCustomerAccount 建账→插交易流水→按 businessTask 开关同步/异步插豆池扣减任务→提交→清余额缓存。异常一律加回豆池缓存。 | IncomeServiceImpl.income | 高[代码验证] |
| BR-INC-014 ➕ | 验资接口 validateIncome：只做超发+条数上限校验和豆池余额回填，不写账户、不发豆池比对 MQ、不扣豆池缓存，用于发放前预检。 | IncomeServiceImpl.validateIncome | 高[代码验证] |
| BR-INC-015 ➕ | 营销豆余额初始化/重算：按可用批次或去重明细聚合各年份金额回填 marketingBalance0-4。initMarketingBalanceByDetail 有前置闸——存在扣除流水任务即返回失败不重算。transferMarketingBalance 把过期桶 marketingBalance0 余额迁移到 marketingBalance1（strict 严格扣加），迁移前须 marketingBeanAmountCheck 对平。 | IncomeServiceImpl.initMarketingBalance / initMarketingBalanceByDetail / transferMarketingBalance | 高[代码验证] |

### 营销豆发放台账流程
```
发放请求 → 豆池超发校验(缓存 decrby) → 条数上限(超限切关联豆池) → 设有效期(发放日+配置天数)
  → 事务:[交易号防重→插主表+明细→负账户插抵扣任务→更新分桶余额→插流水→插豆池扣减任务]
  → 提交 → 清余额缓存
```

---

## 余额与台账（Balance）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-BAL-001 | 用户可见余额 = 普通豆 Balance + 当年营销豆桶 + 下年营销豆桶，只合计这 2 桶，其余 3 桶不计入。jifen-soa 同名 BalanceJfDomainServiceImpl 仅做扩展点校验不参与计算。 | BalanceServiceImpl.balance / getYearMarketingBalance | 高[代码验证] |
| BR-BAL-002 | 明细分两类：普通豆明细查 TransactionDetail（分表），营销豆明细查 marketing_bean_detail；jifen-soa DetailJfDomainServiceImpl 仅扩展点委托。 | TransactionDetailService | 中[代码验证] |
| BR-BAL-003 | 过期由定时任务触发：过期日期取昨天(now.plusDays(-1))；分库范围 ExpireTaskConfig startDbIndex/endDbIndex 默认 1-24 可分片，逐库分页并行；另有 idSet 驱动的按批次过期分支(SingleExpireServiceImpl)，不经此任务流程。 | ExpireTaskServiceImpl.expireWithDay | 高[代码验证] |
| BR-BAL-004 | marketingbeans 是普通豆+营销豆统一台账（非仅营销豆），承载两类豆余额/明细/过期；与 jifen-soa 共库，JSF 直调（非 MQ）。 | UserAccounts / marketing_bean / TransactionDetail | 中[代码验证] |
| BR-BAL-005 | 即将过期查询：当前接口 marketingExpiresList 按 startDate/endDate 区间扫 marketing_bean(bean_state=1)分页；旧 expiresList/daysToComeExpiresBeansList 已 @Deprecated，expiresList 区间覆盖年底时叠加普通豆过期量(queryCommonPointsExpire)，daysToComeExpiresBeansList 有按日期 key 缓存。 | MarketingExpiresServiceImpl.marketingExpiresList / expiresList / daysToComeExpiresBeansList | 高[代码验证] |
| BR-BAL-006 | 冲销(chargeBack)与回滚(rollback)语义不同：冲销=追撤已消费批次(marketing_bean_detail.charge_back_status 0/1/2、charge_back_amount 累计)；回滚=撤销/还原批次(见 BR-CSM-003)。 | ChargeBackServiceImpl / RollBackServiceImpl | 高[代码验证] |
| BR-BAL-007 | 余额查询返回 Balance + 当年桶 + 下年桶合计；marketingbeans.BalanceServiceImpl.balance 计算，区别 jifen-soa 同名 BalanceJfDomainServiceImpl（仅扩展点校验）。 | BalanceServiceImpl.balance | 高[代码验证] |
| BR-BAL-008 | 营销豆余额按「过期年份 % 5」分 5 桶存 UserAccounts.marketing_balance_0~4，免每次查余额扫批次 SUM。 | calcYearIndex / setYearMarketingBalance | 高[代码验证] |
| BR-BAL-009 | 当年桶 = calcYearIndex(当前日期)；下年桶 = (calcYearIndex+1)%5。 | calcYearIndex / getYearMarketingBalance | 高[代码验证] |
| BR-BAL-010 | 过期前置余额校验：先比 5 桶之和 == 可用批次余额之和；不等则兜底比当年桶 == 当年区间可用批次金额(当年桶对平也放行)，再不平拒绝。兜底基准取昨天(addDay(now,-1))，区间[昨天所在年1月1日,下年1月1日)。 | AbstractService.marketingBeanAmountCheck / checkCurrentBalance | 高[代码验证] |
| BR-BAL-011 | 按日期过期事务：①交易防重 insertTransactionCode → ②扣减分桶余额(乐观锁 WHERE marketing_balance_X>=扣减量,0行回滚) → ③批次置过期(expireBatchMarketingBeanAndDetail：state=3、balance=0，SQL 附 end_time<=NOW and bean_state=1 and yn=1，插过期流水 operate_type=4) → ④插普通豆负向流水 → ⑤删过期任务 → ⑥提交。前置校验在事务外。idSet 分支(SingleExpireServiceImpl)无前置 check、不删任务。 | SingleExpireTaskServiceImpl.singleExpireHandle（按日期过期单用户）；idSet 分支 SingleExpireServiceImpl.singleExpireHandle。注：名为 expireMarketingBean 的方法属 ExpireTaskServiceImpl（分库扫描调度器，private），勿与单用户过期事务混淆 | 高[代码验证] |
| BR-BAL-012 | 普通豆按笔发放即设 end_time=次年最后一刻(getNextYear)；年底由批量任务按「年度 FIFO 聚合」算应过期量(expireYear 年底前收入 − 截至执行日消费=上年结余次年底过期、当年新发不过期)，按 pin 调 consumeBeans 扣除(SN=jposexpire_{year}_{pin} 每年幂等一次)。 | IncomeServiceImpl.setExpireDateAndAmount（普通豆豆池分支 getNextYear）；过期算法在 jposexpire 域 | 中[代码验证] |
| BR-BAL-013 | 即将过期提醒：统计未来 N 天(默认 7，优先级 入参>max(jimdb expireDayMaxKey hash,应用配置)>7)过期营销豆，≥阈值(expireNoticeTaskConfig.expireNum 默认 1000)发 MQ(topic=expireMarketingBeanNoticeTopic 配置项)；同一 pin 当天只触发一次(jimdb NX 锁≈22-24h TTL)；缓存天数取值失败重试 3 次。 | ExpireNoticeTaskServiceImpl.expireNoticeWithDay / getExpireDayNum | 高[代码验证] |
| BR-BAL-014 | 负账户抵扣：发放/回滚事务内当 Balance<0 插抵扣任务(DeductionTask)，由 SingleDetectServiceImpl 异步消费：抵扣额=min(批次可用营销豆,|余额|)；批次须 NOT_USED 且未过期且余额>0 否则删任务跳过；扣满整批置 USED。 | IncomeServiceImpl.income / SingleDetectServiceImpl.singleDetectHandle | 高[代码验证] |
| BR-BAL-015 | 余额缓存：乐观先查 Redis(CACHE_JINGBEAN_CUSTOMER_ACCOUNT+base64(pin))miss 查库异步回填，悲观直查库异步刷缓存；路径由 isPessimisticWithBalance 控制，开关 isBalanceFromCache 强制走缓存；时长 customerBalanceCacheTime 可配。 | AbstractService.getCustomerAccount / isPessimisticWithBalance | 高[代码验证] |
| BR-BAL-016 ➕ | 普通豆专用余额查询 normalBalance：与合并余额 balance 不同，原样返回普通豆 Balance + 5 个营销豆分桶 marketing_balance_0~4（不做当年/下年合计），供下游分桶可见性需求；缓存/悲观路径同 BR-BAL-015。 | NormalBalanceServiceImpl.normalBalance | 高[代码验证] |

---

## 消费扣减/回滚/冲销/逆向退豆（Consume，marketingbeans 实际落账）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-CSM-002 | 前置校验与扣减分两层：①前置（活动规则/状态/有效期/站点）由 jifen-soa 扩展点完成；②扣减在 marketingbeans。普通消费有 checkBalanceSufficient、不允许扣负(subtractCustomerBalance)、账户不存在报 NO_PIN、开头黑名单拦截；强制消费无余额校验、允许扣负(enforceSubtractCustomerBalance)、账户不存在自动建负账户、无黑名单。 | ConsumeServiceImpl.consume / EnforceConsumeServiceImpl | 高[代码验证] |
| BR-CSM-003 | 回滚以新增流水实现：循环每笔原扣批次先插 ROLLBACK 明细(operate_type=3 正额)；未过期(endTime≥now 且 state∈可用/已用)恢复余额、置可用、累加分桶、负账户插抵扣任务；已过期(endTime<now)额外插 EXPIRE 明细(operate_type=4 负额对冲)累计过期金额拿不回，仅原批次 USED 且 balance=0 才置 EXPIRE。过期批次=ROLLBACK+EXPIRE 净额 0。注：此为「消费回滚」(撤销扣减)。 | SingleMarketingConsumeRollbackNewServiceImpl.marketingBeanRollBackProcess | 高[代码验证] |
| BR-CSM-003B ➕ | 发放回滚(rollBack，区别于 CSM-003 消费回滚)：撤销一笔 income 发放——回滚交易号=原码+_BACK 幂等查重，扣回用户当年/跨年分桶余额(subtractCustomerBalance)，将原发放营销豆批次置 **bean_state=4 作废(CANCEL)**、balance=0，插 ROLLBACK 明细+普通豆回滚流水。证明 bean_state=4 为活跃写状态(非死状态)。 | RollBackServiceImpl.rollBack | 高[代码验证] |
| BR-CSM-007 | 营销豆批次扣减顺序：实际异步扣减按桶逐年(当年起+1循环5年)取本桶可用批次，DB 排序 end_time→create_time(早到期先扣)。注：旧内存排序 caculateUpdateMarketingBean 多一层 balance(endTime→balance→createTime) 已废弃无调用。 | SingleConsumeTaskServiceImpl.doConsumerYearMarketingBalace / MarketingBeanMapper.queryAvailableMarketingBean | 高[代码验证] |
| BR-CSM-008 | 消费分摊默认 3 层=当年营销豆→明年营销豆→普通豆；仅当 !yearEndExpireStop 且 inDayList(交易日命中年底列表) 时，在明年营销豆前插「年底将过期普通豆」层(取 queryCommonPointsExpire 与普通豆余额较小值)。 | ConsumeCalcServiceImpl.consumeCalc | 高[代码验证] |
| BR-CSM-009 | 退还双路径：回滚 Rollback=结算卡单撤销(还原原批次)；逆向退豆 reverseChargeback=退款退货逐笔新发补偿，异步两阶段(chargeBack 同步入队，dayData 逐笔新发在异步 worker)。 | ChargeBackServiceImpl.chargeBack / reverseChargeback | 高[代码验证] |
| BR-CSM-010 | 退豆新旧版路由：newTaskFlag=="1" 走新版 NewService，否则旧版；newTaskFlag 由 pin 灰度开关 isHitMarketingBeanSwitch 在入队时写入(非调用方传)。 | SingleChargeBackTaskAdapter.singleChargeBackTaskHandle / SwitchTool.isHitMarketingBeanSwitch | 高[代码验证] |
| BR-CSM-011 | 退豆降级：新版异步路径降级跳过过期计算、统一发 180 天营销豆(addDayLastSecond,180)；同步/旧版异步降级按条数/金额阈值发普通豆或营销豆(无固定 180)。 | SingleChargeBackTaskNewServiceImpl / SingleRefundTaskNewServiceImpl | 高[代码验证] |
| BR-CSM-012 | 退豆超发校验：请求 > (消费营销豆 − 已退) 拒(同步判定 ChargeBackServiceImpl，该路径不发 MQ)。风控监控 MQ 独立：仅异步首次发、正常/超发均发(超发标异常)、受 isSendRiskMonitorMqStop 控制，落点在三异步 worker。 | ChargeBackServiceImpl.chargeBack / SingleChargeBackTaskNewServiceImpl.sendRiskMonitor | 高[代码验证] |
| BR-CSM-013 | 退豆达条数上限或 < 阈值(isLimitThreshold：maximumNumberExceeded 或 amount<chargeBackBeanAmountThreshold)改发普通豆。 | ChargeBackServiceImpl.isLimitThreshold | 高[代码验证] |
| BR-CSM-014 | Refund 退并转：transferAmount 转移产生新旧两条对冲流水，主路径继承原批次有效期(setEndTime(oldBeanDetail.getEndTime()))；降级开关开/找不到原流水兜底发 180 天。 | SingleRefundTaskNewServiceImpl.buildNewTransferMarketingBeanDetail / buildOldRefundMarketingBeanDetail | 高[代码验证] |
| BR-CSM-015 ➕ | 逆向过期查询底层：JSF 门面 MarketingResourceJsfImpl.reverseMarketingExpiresBeansDetail 仅做 VO 转换并委托 ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail（实际承接逻辑层），返回可申请退款额/已过期额/即将过期额，供退款补偿计算。 | ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail（MarketingResourceJsfImpl.reverseMarketingExpiresBeansDetail 仅转发） | 高[代码验证] |
| BR-CSM-016 | 消费幂等(普通+强制共用两道)：①查重复交易缓存 queryDeductAmountFromCache 命中→REPEAT；②落库 insertTransactionCode 唯一约束 UniqueException→REPEAT 并回查原金额。 | ConsumeServiceImpl.consume / EnforceConsumeServiceImpl | 高[代码验证] |
| BR-CSM-017 | 消费拆分两路：①默认 consumeCalc 按 BR-CSM-008 分摊；②入参含 consumeDetailRequest 走 splitMarketAmount 只拆 2 层(当年→明年营销豆，普通豆数=入参 generalAmount)，checkBalanceSufficient 分别校验。 | ConsumeServiceImpl.consume / ConsumeCalcService.splitMarketAmount | 高[代码验证] |
| BR-CSM-018 | 退豆(chargeBack)入口门槛：①必须营销豆豆池(isMarketing!=1→PARAMETERS_ILLEGAL)②扣除记录含营销豆(marketingAmount==0→MARKETING_TRANSACTION_NOT_EXIST)；按子单查父单(invokeOrderRelationService)+pin+父单分布式锁(10s)。 | ChargeBackServiceImpl.chargeBack | 高[代码验证] |
| BR-CSM-019 | 黑名单 pin 开关：普通消费开头 isBlackPinSwitch 开且 pin∈blackPinList 直接拒；强制消费无此分支(违规回收类不受黑名单限制)。 | ConsumeServiceImpl.consume | 高[代码验证] |
| BR-CSM-022 ➕ | 纯普通豆扣减 normalConsume：独立入口，只扣普通豆 Balance（不涉营销豆分桶、无黑名单、无 consumeCalc 分摊）。事务=交易号防重→moreThanZeroAfterSubtractCustomerAmount 原子扣减(扣后<0 即回滚拒 BALANCE_INSUFFICIENT)→插普通豆明细→提交→清缓存。重复交易号 UniqueException→REPEAT。 | NormalConsumeServiceImpl.normalConsume | 高[代码验证] |

### 监控/对账子系统（每小时扫描→告警，➕ 新增）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-CSM-020 ➕ | 逆向/回滚/消费/抵扣/退款各有数据监控 worker：每小时定时(可开关+Redis 分布式锁防重)逐库扫超时未执行任务(退单任务 >10 分钟未跑)，>0 即 businessAlarm 告警；不修数据只报警。 | ChargeBackTaskDataMonitorWorker / RefundTaskDataMonitorWorker / RollbackConsumeTaskMonitorWorker / ConsumeTaskDataMonitorWorker / DuctionTaskDataMonitorWorker | 高[代码验证] |
| BR-CSM-021 ➕ | 过期账户对账：ExpireAccountDataMonitorWorker 扫当年起至昨天 23:59:59 区间逐库逐 200 表 marketing_bean，将各库结果写缓存(1h)，全 24 库齐全后发现未执行过期账户即告警。 | ExpireAccountDataMonitorWorker.singleExecute / ExpireTaskDataMonitorWorker | 高[代码验证] |

### 三条逆向语义（CN5，代码层区分）

| 语义 | 触发 | 行为 | 调用方 |
|------|------|------|--------|
| 回滚 Rollback | 结算卡单撤销消费 | 每笔记 ROLLBACK；未过期还原(余额+状态)，已过期再记 EXPIRE 对冲(拿不回) | 结算中台 |
| 逆向退豆 reverseChargeback | 退款退货 | dayData 逐笔新发补偿，主路径继承原有效期、降级 180 天 | 聚宝盆 |
| 过期 Expire | 超有效期 | 失效扣除 | 定时任务 |

> 2026-01-01 改造：逆向退豆从"重算 90 天"翻转为"继承原有效期"，动机=反刷单逃避过期。[PM 口述 + 实证#10；代码现状已无 90 天逻辑，主路径=原有效期、降级=180 天]

### 强制消费 vs 普通消费（marketingbeans 扣减类差异）

| 扣减环节 | 黑名单拦截 | 余额充足校验 | 扣负 | 账户不存在 |
|--|------|------|------|----------|
| 普通消费 ConsumeServiceImpl | ✅ isBlackPinSwitch | ✅ checkBalanceSufficient | ❌ 不允许 | 报错 NO_PIN |
| 强制消费 EnforceConsumeServiceImpl | ❌ 无 | ❌ 不校验 | ✅ enforceSubtract | 自动建负账户 |
