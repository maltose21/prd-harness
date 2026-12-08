# newsoa.jpos 业务规则（权威正文）

> 本文件为 BR 权威副本。BR ID 前缀 **BR-JOB-**（本应用专属，已核 applications/ 无冲突；对应 points-admin-job 定时任务域）。
> 来源：源码逐文件核对（~/jd-repos/newsoa.jpos，2026-06 全量重核）。锚点列写 ClassName.method（不含行号，避免随代码漂移）。技术名仅作内部代码真相引用，PRD 正文不出现。
> ⚠️ 归属边界：本仓 BR 是"任务编排/过滤/触发/统计/提醒"侧规则；实际发放/扣减/回滚的**落账记账**规则在 jifen-soa/marketingbeans，不在此。
> 置信度：高=已读代码确认；中=部分代码推断；待验证=未能确认（保留规则并标记）。

## 发放任务生成（订单，MQ→任务表）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-01 | 订单京豆只对"完成态"订单发放（订单状态须为 FINISH），非完成态过滤掉跳过该规则 | JpeasOrderTaskServiceImpl.ruleFilter | 高 |
| BR-JOB-02 | 订单时间过滤按活动时间类型选取：dateType=0 取下单时间，=1 取完成时间；须**严格落在**活动起止区间内（晚于开始且早于结束，端点不含） | JpeasOrderTaskServiceImpl.ruleFilter / JpeasTaskServiceBase.filterTime | 高 |
| BR-JOB-03 | 订单发放为**顺序 AND 过滤链**（非优先级栈）：状态→时间→支付类型→配送类型→订单来源→地域→订单类型(含企业渠道排除)→用户级别→电子发票→机构→父子单处理，再逐 SKU 过滤自营/POP·三级分类·SKU·PIN；任一不过即返回 null 跳过该活动规则、继续下一条规则 | JpeasOrderTaskServiceImpl.ruleFilter | 高 |
| BR-JOB-04 | 企业渠道订单（商采平台订单，erpChannelOrderType=BUSINESS）一律排除不发京豆；该排除与"订单类型不匹配"合并在同一判定中（满足其一即跳过） | JpeasOrderTaskServiceImpl.ruleFilter | 高 |
| BR-JOB-09 | 按子单/父单发放由活动条件(orderRelationType)决定；按父单需子单**全部完结（完成或取消）**才发——判定口径为**订单中间件返回的子单号列表数 = 订单关系表子单数**（非 OCS；中间件只返回已完结子单，相等即代表全部到终态）。中间件返回空列表则本次不生成任务且**保留 MQ 任务待下次重跑**；子单数≠关系表数则本次不生成任务 | JpeasOrderTaskServiceImpl.handleHasParentOrder | 高 |
| BR-JOB-10 | 金额明细取数：付款金额类型 paymentAmountType=1 取折后价(DISCOUNT_AFTER)，否则折前价(DISCOUNT_BEFORE)，调 OCS 按订单取 SKU 级明细；取不到金额(明细为空)抛异常不发 | JpeasOrderTaskServiceImpl.ruleFilter / OcsService.fetchAmountDetails | 高 |
| BR-JOB-11 | 发放数量口径三选一：①固定额度(FIXATION)=订单金额≥该档 endValue 才发该档京豆；②阶梯额度=金额落 [initValue, endValue] 区间发对应京豆(命中首档即止)；③无额度类型则按规则 issueQuantity 指定发放数 | JpeasOrderTaskServiceImpl.ruleFilter | 高 |
| BR-JOB-12 | 京豆按各 SKU 金额占比拆分：占比按 6 位精度 HALF_DOWN 后乘总豆数再向上取整(每 SKU 至少 1，若取整为 0 但占比>0 补 1)；最后一个 SKU 取"总额−其余之和"补差，保证拆分总和=发放总额 | JpeasOrderTaskServiceImpl.ruleFilter | 高 |

## 用户与商品过滤（发放公共前置）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-05 | 用户级别过滤：当规则设置了级别限制时，京享值(totalScore)<201 分判为风控用户，不享任何会员权益直接淘汰 | JpeasTaskServiceBase.filterUserLevel | 高 |
| BR-JOB-06 | 用户级别匹配支持注册/企业等级、京享值 4 档、PLUS 试用期/正式期多口径，命中其一即通过；规则未限级别(userLevels=null)则直接放行(此时不查 201 风控) | JpeasTaskServiceBase.filterUserLevel | 高 |
| BR-JOB-07 | 自营/POP 商品按 productId 阈值判定：<10 亿(1000000000)为自营，否则 POP；仅当规则只限定一种商品类型时才校验 | JpeasTaskServiceBase.isSelfProduct / filterPinAndProduct | 高 |
| BR-JOB-08 | 商品 SKU、PIN 过滤查活动规则明细表是否存在导入项(findIfExist)；三级分类过滤仅当 productCatalogsFrom=LIMIT 时生效，经 CRS 取三级分类、取不到分类直接抛异常。地域过滤独立在订单服务(查规则明细表 ISSUE_AREA，-1=不限) | JpeasTaskServiceBase.filterPinAndProduct / JpeasOrderTaskServiceImpl.filterArea | 高 |

## 评价/晒单发放

> 注：JpeasCommentTaskServiceImpl 类上 @Service 被注释，但在 job 部署 spring-config-job.xml 以 XML bean 显式装配，本仓 job 实际运行。

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-13 | 评价/晒单类型互斥：消息 type=product 且规则=评价(COMMENT)，或 type=order 且规则=晒单(SHARED)，才匹配 | JpeasCommentTaskServiceImpl.filterType | 高 |
| BR-JOB-14 | 评价发放单位：按件(PIECE)直接发规则 issueQuantity；按倍数(TIMES)发"issueQuantity×20"（基数常量 COMMENT_JPEAS_BASE=20） | JpeasCommentTaskServiceImpl.ruleFilter | 高 |

## 退货扣减

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-15 | 退货扣减金额=原发放订单台账记录的发放京豆数(OrderAccountDetail.incomeNumber，按活动+SKU+订单查)，无台账记录则不生成扣减任务 | JpeasRefundTaskServiceImpl.ruleFilter / OrderAccountDao.query | 高 |
| BR-JOB-16 | 退货查活动规则范围含"进行中(ONGOING)+已结束(FINISHED)"两态（区别于发放仅查进行中） | JpeasRefundTaskServiceImpl.doJpeasTaskJob | 高 |
| BR-JOB-48 | 退货/扣减按子父单一致：活动按父单送时，用父单号(fetchParentOrderId)查原发放台账并生成扣减；查不到父单则退回用本订单号 | JpeasRefundTaskServiceImpl.ruleFilter / JpeasAccountTaskServiceBase.deductJpeas | 高 |

## 定向投放/扣除

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-17 | 定向 2018-07-26 升级后按导入人数(jingbenPersonNum)发；活动开始时间在该日期前的(仍在审批中)按旧规则数(rule.issueQuantity)发放 | JpeasTargetTaskServiceImpl.doJpeasTaskJob | 高 |
| BR-JOB-18 | 定向重复 PIN 拆多笔：每笔独立京豆数(jingBeanPerNumber)与业务单据(bill1/bill2)，逐条插入发放任务；非重复 PIN 插一条 | JpeasTargetTaskServiceImpl.doJpeasTaskJob | 高 |
| BR-JOB-19 | 定向 PIN 须先转注册 PIN(getUserBasicInfoByPinWithMask)，转换不到(为空)则跳过该 PIN | JpeasTargetTaskServiceImpl.doJpeasTaskJob | 高 |
| BR-JOB-49 | 定向规则处理完该规则全部导入项后，事务内将活动与活动规则状态置为已结束(FINISHED) | JpeasTargetTaskServiceImpl.doTransaction | 高 |

## 发放/扣减执行（任务表→京豆财务 JSF）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-20 | 发放执行幂等：以确定性 UUID(SN) 做唯一标识——订单=活动+订单号；评价=活动+订单+商品；定向="target_award"+任务id；财务返回成功或"重复(REPEAT)"均视为成功并记台账(addAccount，EXPEND) | JpeasAccountTaskServiceBase.awardJpeas / JPeasEntityUuidUtil | 高 |
| BR-JOB-21 | 扣减为不可逆写：先查原发放交易存在(queryTransaction，validateJingBeanCost)才扣；扣减 UUID 与发放 UUID 不同(getOrderDeductJPeasUuid/getCommentDeductJPeasUuid)；扣减与消费同一接口 enforceConsume，同标识只扣一次；扣减仅成功(isSuccess)才记台账(INCCOME)，不容忍重复 | JpeasAccountTaskServiceBase.deductJpeas / validateJingBeanCost | 高 |
| BR-JOB-22 | 任务类型与扣/发路由：退货任务(REFUND)、或定向"扣除"型(TARGET 且 targetType=1/DEDUCT)走扣减；其余走发放 | JpeasAccountTaskServiceBase.doTransaction | 高 |
| BR-JOB-23 | 发放前活动超额预校验：已支出 expendNumber > 活动发放总量 issueTotal 则立即停活动与规则(STOPED)并放弃本次发放；定向类型(TARGET)不做此超额校验直接放行 | JpeasAccountTaskServiceBase.isAwardExceed | 高 |
| BR-JOB-24 | 发放数 jpeasNum≤0 则跳过财务调用直接视为成功并删任务；发放/扣减执行成功(flag=true)后事务内删除任务表记录；执行**因抛异常失败**则事务回滚、任务不删待下次重试；执行**正常返回失败(flag=false，如财务返回非成功/扣减验证未通过)**则不删任务直接 return（无显式回滚，任务保留待下次重跑） | JpeasAccountTaskServiceBase.doTransaction / awardJpeas | 高 |

## 总台账与超额停活动

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-25 | 总台账防重：按交易码 Redis 自增计数(ALL_ACCOUNT_REPEAT)，>1 判重复并删记录返回 | JpeasAccountAllJobImpl.singleHandle | 高 |
| BR-JOB-26 | 总台账超额二次校验(正常活动)：当累计支出≥发放总量时走财务豆池实时余额，余额≤0 且不在白名单才真正停活动(STOPED+停止日志+清活动缓存)；否则按"发放总量−豆池余额"修正支出统计(防中间件误差) | JpeasAccountAllJobImpl.singleHandle / JingBeanPoolJsfRPC.getBeanPoolBalanceById | 高 |
| BR-JOB-27 | 停活动预警豁免：活动一级分类为 POP(10117)、供应商(10152)或已停止(STOPED)的活动不发停止邮件/咚咚；同活动 1 秒内只发一次预警(ALL_ACCOUNT_REMINDER_MESSAGE 自增<2) | JpeasAccountAllJobImpl.singleHandle / WarningActivityService.changeStatus | 高 |
| BR-JOB-28 | 回滚来源(INTERFACE_ACCOUNT_ROLLBACK)不计入收支统计；发放(EXPEND)计支出、扣减(INCCOME)计收入，并按"年_月_日_活动"维度日累加缓存；仅主站(JDCOM)再按营销/普通豆分桶累加 | JpeasAccountAllJobImpl.singleHandle / incrActivityStatisticsConsumeCache | 高 |
| BR-JOB-29 | 营销豆判定：活动关联豆池(relationBeanPoolId 非空)且实体业务号=活动京豆业务号，或业务号经开关被标记转营销(SwitchTool.isTransToMarketing) | JpeasAccountAllJobImpl.isIsMarketing | 高 |
| BR-JOB-54 | 总台账不仅消费本仓任务产生的发放/扣减(WORK_ACCOUNT_ORDER/COMMENT/TARGET/REFUND)，还接收**外部接口推送**的台账来源(INTERFACE_ACCOUNT_ADD/DEDUCT/FDEDUCT/EXCHANGE/ROLLBACK)：前四类与回滚均落入"其他(OTHER)"分级台账且**以交易流水号(SN)为业务号**；其中回滚(ROLLBACK)不计入收支统计(见 BR-JOB-28)，其余接口来源照常按收/支累加 | JpeasAccountAllJobImpl.singleHandle | 高 |

## HBase 分级台账

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-30 | HBase 台账三步分级写(用户台账→活动/兑换台账→订单台账)按状态位断点续做：每完成一步进度+1，中途失败按已完成进度保存状态(updateTaskStatus)下次从断点续做，三步全完删任务；终态=订单台账完成(ORDER_ACCOUNT_FINISHED) | JpeasHbaseAccountTaskServiceBase.doAccountTask | 高 |

## 财务明细与收支风控

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-31 | 财务明细处理并发控制：主锁按 PIN 自增串行(同 pin 同一时刻仅一条在处理，锁计数>20 强制释放防死锁)；去重按"pin+交易码"标记(已存在则判重复不重复累加) | FinanceDetailMessageJobImpl.singleHandle | 高 |
| BR-JOB-32 | 收支风控四类阈值预警：单笔收入/单笔支出/多天累计收入/多天累计支出，按"业务号-规则类型"取配置阈值(beanNum[-天数])，达阈值落预警表(BeanIncomeExpendWarn)；总开关 isCheckIncomeExpendWarnIsStop 可停 | FinanceDetailMessageJobImpl.checkPinIncomeExpend | 高 |
| BR-JOB-50 | 财务明细日聚合：明细金额>0 计入收入、<0 取绝对值计入支出，按 pin×日累加用户日收支(UserStatisticsDayHbase，业务号去重存入 set)，并按 pin×日×业务号累加(UserBusinessDayHbase) | FinanceDetailMessageJobImpl.singleHandle / calculateBusinessDate | 高 |
| BR-JOB-51 | 财务明细处理时为每个 pin+当日生成一条 APP 动账推送记录(PushMessage，PUSH_PIN_DATE_MESSAGE 防重每日一条)，作为每日动账推送任务的来源 | FinanceDetailMessageJobImpl.singleHandle | 高 |

## 过期提醒（Push/短信/AI外呼）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-33 | 过期提醒夜间不推送：仅在配置时段(DUCC appPushStartTimeStr/EndTimeStr，默认 10:30:00-12:30:00)内推送，时段外退出；Push/短信/AI 共用同一时段配置 | ExpireNoticePushTaskServiceImpl.handlerPush / DuccConfig | 高 |
| BR-JOB-34 | 过期推送任务级执行锁(固定 key、值存机器 IP，多机仅一台抢到执行)+单 PIN 级锁(避免并发处理同一用户)，三渠道各自独立锁 key | ExpireNoticePushTaskServiceImpl.handlerPush / singleHandler | 高 |
| BR-JOB-35 | 过期推送按推送周期防重(策略 pushInterval 天，默认 7)，防重 key 过期时间叠加随机抖动(减 0~3600 秒，短信/AI 另减 8 小时)避免集中过期 | ExpireNoticePushTaskServiceImpl.singleHandler / DuccConfig | 高 |
| BR-JOB-36 | Push 推送成功后才置同步标记(SYN_LOCK)放行短信；短信任务校验当天该 pin 已推 Push(同步标记已存在)才发短信，否则删记录不发(开关 pushAndSmsSynSwitch 控制) | ExpireNoticePushTaskServiceImpl.singleHandler / ExpireNoticeSmsTaskServiceImpl.singleHandler | 高 |
| BR-JOB-37 | 推送策略匹配：经海路用户标签→人群 key→匹配"启用且推送类型一致"的策略→用户过期豆数落 [minNumber,maxNumber] 区间命中；标签服务降级或无标签/无人群 key 走兜底，AI 外呼无兜底则不推(返回 null) | ExpireNoticeConfigServiceImpl.getExpireNoticeStrategyDTO | 高 |
| BR-JOB-38 | 短信兜底：过期豆数<阈值(EXPIRE_NOTICE_NUM_THRESHOLD)不发(标记不满足条件)；统计天数默认 expireDayNum(7)，推送周期默认 smsCycleDays(7) | ExpireNoticeConfigServiceImpl.getSmsDefaultStrategyConfigDTO | 高 |
| BR-JOB-39 | 短信须取到用户手机号才发；取不到用户信息/手机号视为"发送成功"(标记不满足条件 UNQUALIFIED、删任务，不阻塞重试) | ExpireNoticeSmsTaskServiceImpl.sendSmsMessage | 高 |
| BR-JOB-40 | AI 外呼批次时间：开始=当前时间，结束=当前+24h；每个号码生成外呼任务 UUID(按业务码)，外呼接口返回失败则抛异常重试(并删防重 key) | ExpireNoticeAiTaskServiceImpl.sendAiMessage | 高 |

## 每日动账推送

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-41 | 每日动账推送门槛：前一天收入≥收入阈值 或 支出≥支出阈值(DAILY_BILL_*_THRESHOLD，默认各 1000，可配)才推；按收入/支出/两者三种文案(textPlanId)分发；总开关 isPushMessageJobIsStop 可停 | PushMessageJobImpl.sendMobileMqMessage | 高 |
| BR-JOB-42 | 动账推送同 pin 同日防重(PUSH_APP_MESSAGE)；消息有效期取配置 invalidDay，最小不低于 3 天 | PushMessageJobImpl.sendMobileMqMessage | 高 |

## 数据清理与统计

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-43 | MQ 防重表只清 10 天前记录，分页 1000 批量循环删至无 | MessageAvoidRepeatTaskServiceImpl.cleanMessage | 高 |
| BR-JOB-44 | 过期提醒日志(200 张分表 1~200)保留默认 30 天(clearNoticeLogDayAgo)：先逐表算停止 id 再分批限速清理(每批默认 2000、批间 sleep)；分布式锁(值存 IP)防多机并发；清理暂停开关(clearNoticeIsStop)可中断 | ClearNoticeLogTaskServiceImpl.clearData / doExecuteClear | 高 |
| BR-JOB-45 | 当月收支统计取"昨天"所在年月(避免跨月边界用前一天)；全量收支统计独立运行 | JposExpireTaskService.doJposExpireCurrentMonthTask / doJposExpireAllTask | 高 |

## 任务守护与监控

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-46 | 状态守护：仅当开关(statusDaemonSwitch)开启，将处于"处理中(DOING)"且修改时间超过守护间隔(默认 60 分钟)的过期推送任务回置"待处理(WAITING)" | StatusDaemonTaskServiceImpl.statusDaemonExpireNoticePush | 高 |
| BR-JOB-52 | 未执行任务计数监控：仅当开关(calculatorSwitch)开启，统计过期 Push 表中"待处理"任务数 + 过期短信表全部任务数（短信侧不带状态过滤，统计全表），分别上报 UMP(points-admin-job_task_num_count_size 下 countExpireNoticePush/countExpireNoticeSms) | CalculatorTaskServiceImpl.handlerTask | 高 |

## 回滚补偿（job 部署中已注释停用）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-47 | 回滚补偿仅当财务返回非"成功(0000)"且非"已回滚(0008)"时抛异常重试，幂等容忍重复回滚；本 Listener 在 job 部署 mq.xml 已注释，平行定时任务 RollbackJpeasTaskJob 亦注释，均停用 | RollbackListener.onMessage | 高 |

## 多站点兼容

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-53 | 非主站(非 JDCOM)场景：总台账防重 key、活动日统计 key、过期提醒预警 key 均按站点(site)加前缀隔离；HBase 分级台账明细按 site 回填，主站走默认前缀 | JpeasAccountAllJobImpl.singleHandle / JpeasHbaseAccountTaskServiceBase.doAccountTask | 中 |

---

## 跨应用引用（非本仓正文，仅依赖标注）

- **京豆余额/有效期/批次记账**：真相在 marketingbeans（普通豆 FIFO 次年底过期、营销豆分桶、回滚/逆向退豆/过期三语义），见 ../marketingbeans/knowledge/business-rules.md（BR-BAL/BR-CSM 族）。本仓发放/扣减只生成任务并触发 JSF，BR-JOB-20/21/23/24 是编排侧幂等/超额/路由规则，非落账规则。
- **发放主体校验/风控/扩展点**：在 jifen-soa，见 ../jifen-soa/knowledge/business-rules.md（BR-INC 族）。本仓 BR-JOB-05/06/07/08 是 job 侧过滤，与 jifen-soa 发放前置校验是不同执行点。
- **回滚 vs 逆向退豆 vs 过期 三逆向语义**：边界正文在 domains/finance/knowledge/reverse-semantics.md（CN5）。本仓 BR-JOB-47 仅覆盖"回滚补偿消费"侧，且 job 部署已注释停用。
