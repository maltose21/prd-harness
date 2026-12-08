# points-expire 业务规则（权威正文）

> 本文件为 points-expire 应用 BR 权威副本。BR ID 前缀 **BR-EXP-**（普通豆过期，避免与 BR-INC/CSM/BAL/POP/ACT 冲突）。
> 来源：源码 ~/jd-repos/points-expire（codegraph + 直读逐行确认，2026-06）。
> 全文业务语言为主；锚点列写 `ClassName.method`（代码真相层内部引用，不写行号——行号会随代码漂移）。
> 置信度：高=读过代码确认 / 中=结合配置或上下游推断 / 待验证=未能确认（保留并标记）。
> ⚠️ 关键口径校正（与旧版差异）：京豆主站积分类型枚举为 **site=301 / tenantId=1024 / pointsType=0 / yearOffset=-1 / useLowCase=false**（普通豆 pointsType=0，非 1024）；年份偏移 yearOffset 取值含 **0（过当年，如体育/爱到佳）/-1（过去年，主站）/-2（过前年，伊藤）**。

## 核心过期计算（次年底过期 + FIFO 聚合）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-EXP-001 | **普通豆过期公式**：预计过期数 = 年底余额 + 年度支出(负值) + 12月支出(负值)；结果 <=0 时过期数归 0、状态置「无过期京豆」(9)；>0 时状态置对应计算成功态。三处算同一公式（余额任务初算、年度支出任务、12月支出任务）。 | UserYearStatisticsCalcHandler.setUserYearBalanceEntity / setUserYearBalanceEntityByLastMonth；UserYearBalanceBeansCalcHandler.calcUserYearBalanceByPin | 高 |
| BR-EXP-002 | **次年底过期 + 年份偏移**：过期时间统一为「当前自然年最后一秒(12-31 23:59:59)」，与积分类型无关。过期哪一年由积分类型枚举 yearOffset 决定：主站=-1(过去年)、体育/爱到佳=0(过当年)、伊藤=-2(过前年)，其余天地汇/京喜/7鲜等多为 -1。 | PointsTypeEnums；DateUtils.getEndSecond；UserYearStatisticsCalcHandler.setUserYearBalanceEntity | 高 |
| BR-EXP-003 | **年底余额 = 全量流水 FIFO 聚合**：余额按「当前库 + 历史归档库 + 特殊归档库」三库流水累加普通豆金额(commonAmount)，截止过期年 12-31 23:59:59；**仅 historyBackup=true 的积分类型才查两个归档库**，否则只查当前库。 | JingBeanExpireBeansCalcServiceImpl.calcUserYearBalance / calcBalanceByPin / queryDetailList | 高 |
| BR-EXP-004 | **跨库流水去重**：三库流水合并后用 TreeSet 按 (pin, transactionCode, amount) 三字段比较去重，再聚合；去重前后条数差>0 仅打 error 日志告警，不影响聚合结果。 | JingBeanExpireBeansCalcServiceImpl.calcBalanceByPin | 高 |
| BR-EXP-005 | **普通豆金额口径**：单条流水普通豆额 commonAmount = 交易总额 amount − 营销豆额 marketingAmount；amount 为空返回 0；marketingAmount 为空则普通豆额=总额。 | TransactionDetailEntity.getCommonAmount | 高 |
| BR-EXP-006 | **仅算用户侧流水**：聚合 SQL 固定 `accounttype=1`（用户账户），排除业务账户(2)；当前库与归档库映射 select 同名 queryForDetailList。 | TransactionDetailMapper.queryForDetailList / TransactionDetailBackMapper.queryForDetailList | 高 |
| BR-EXP-007 | **当年过期特例(yearOffset=0)**：体育/爱到佳等过期当年豆，无需年度/12月支出统计，次年 1 月 1 日跑年底余额任务即得过期数；此时年底余额计算目标年 lastYear = 当前年−1。扣除任务对 yearOffset=0 的入口状态改为「计算年底余额成功」(1)，而非常规的(5)。 | UserYearBalanceBeansCalcTaskServiceImpl.calcUserYearBalanceHandler；UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansHandler | 高 |
| BR-EXP-026 | **跨库防重处理**：年底余额计算前先用 inCurrentDB(pin,dbIndex,dbNum,tableNum,useLowCase) 校验 pin 是否属当前分库，不属则直接跳过，避免分片重复处理。 | UserYearBalanceBeansCalcHandler.calcUserYearBalanceByPin；PinUtil.inCurrentDB | 高 |
| BR-EXP-027 | **负账户/0余额不记过期**：首次计算年底余额 <=0（含负账户、null）时直接 return，不写过期记录；重试计算仍为 0/null 则按 id 删除已有过期记录。 | UserYearBalanceBeansCalcHandler.calcUserYearBalanceByPin（首算与重试两个重载） | 高 |
| BR-EXP-033 | **余额任务驱动实体=账户表（非流水表）**：年底余额任务遍历的是用户账户表（按 dbIndex×tableIndex 分库分表分页），实际对每个分表逐页全量扫描账户（WHERE 仅剩 id>startId + limit），再对每个 pin 调三库流水聚合；令牌桶限流 + 线程池并发。注：task 虽 put gtDate/ltCreateDate（[过期年 01-01, 当前年 01-01)），但 UserAccountMapper.queryForUserList XML 中 gtDate/ltDate/ltCreateDate 三个 <if> 均已注释，唯一存活时间过滤 DATE_FORMAT(UpdateDate)=#{date} 因 task 从不设 date 而不触发，故该时间窗口过滤当前未生效，传入值为死参。 | UserYearBalanceBeansCalcTaskServiceImpl.calcUserYearBalanceHandler；UserAccountService.queryForUserList | 高 |
| BR-EXP-034 | **年度支出与12月支出按窗口分离**：年度支出任务统计 [次年1月, 上月底] 即 1-11 月支出（截止月==12 月时由 12 月任务单算，年度任务跳过）；12 月支出任务单独统计 `年-12-01 00:00:00 ~ 年-12-31 23:59:59`。两窗口支出均只累加 amount<0 的流水 commonAmount。 | JingBeanExpireBeansCalcServiceImpl.calcUserYearStatistics / calcUserExpend；UserYearStatisticsCalcHandler.calcStatisticsLastMonth | 高 |

## 过期扣除执行（调台账真实扣豆）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-EXP-008 | **扣豆幂等键(SN)**：SN = `points_expire_{site}_{tenantId}_{pointsType}_{year}_{pin}`；提交台账的交易号 transactionCode = `{callerId}_{businessId}_{SN}`，保证同用户同年同积分类型同站点扣豆唯一、可重入。 | TransactionResourceExtensionServiceImpl.convertCustomerTransactionRequestVo | 高 |
| BR-EXP-009 | **重复扣除即成功**：台账返回「重复操作」(0004) 视为扣除成功，状态置「扣除成功」(7)，备注追加「重复操作」。 | UserExpireBeansDeductHandler.updateUserYearBalance；JingBeanResultCode.REPEAT | 高 |
| BR-EXP-010 | **余额不足扣到0**：台账返回「京豆余额不足」(0003) 时查实时普通豆余额；余额>0 按 min(余额,过期数) 重扣（实扣数回写 realExpireBeans）；余额<=0 置「无可扣除」(1001→成功)；查余额接口非成功置「系统异常」(9999)。 | UserExpireBeansDeductHandler.deductExpireBeans；JingBeanResultCode.AWARD_JING_BEAN_NOT_ENOUGH | 高 |
| BR-EXP-011 | **过期窗口期防超扣补偿(仅主站，开关控)**：仅当积分类型为京豆主站(site=301,pointsType=0) 且 reSetExpireBalanceByNormalExpendSwitch 开启时，扣前查「当年 1 月 1 日~当前」普通豆支出(负值)，真实过期数 = 原过期数 + 当年支出；补偿后<=0 则不扣、realExpireBeans 置 0、返回「无可扣除」。 | UserExpireBeansDeductHandler.deductExpireBeans；JingBeanExpireBeansCalcServiceImpl.getNormalExpendBeforeExpire；DuccConfig.getReSetExpireBalanceByNormalExpendSwitch | 高 |
| BR-EXP-012 | **扣除前支出对比闸(开关控)**：contrastDeductSwitch(默认关) 开时，对比本地支出(年度+12月)与月度统计服务逐月合计；不一致或查询失败 → 返回 false 拒绝扣除，状态置「扣除失败」(8)+备注「支出对比不一致」(1003)+业务告警。该校验在「过期数<=0 直接返回」判断之前执行。 | UserExpireBeansDeductHandler.contrastExpireBeans / updateUserYearBalance；DuccConfig.isContrastDeductSwitch | 高 |
| BR-EXP-013 | **模拟扣豆开关**：realDeductSwitch(默认关) 关时仅打日志不真实扣豆，返回「模拟扣豆」(1002)，且**不更新过期表状态**（updateUserYearBalance 对 1002 直接 return）。 | UserExpireBeansDeductHandler.deductExpireBeans / updateUserYearBalance；DuccConfig.isRealDeduct | 高 |
| BR-EXP-014 | **总代用户永不过期**：用户注册类型 regType=130 时标状态「总代用户」(10)、不参与扣除；推送日志备注追加「[总代用户]」。 | UserYearStatisticsCalcHandler.checkGeneralAgent / updateGeneralAgent；ExpireBeansPushMessageServiceImpl.initMessagePushLogEntity | 高 |
| BR-EXP-028 | **过期文案带年份(仅主站，按 site 判定)**：扣豆备注 memo 默认拼「过期年份+文案」；当站点 ≠ 京豆主站(site=301) 时去掉年份只用文案。注：年份前缀只看 site=301（与 BR-EXP-011 防超扣同时看 site=301+pointsType=0 不同），其余站点不加年份。 | TransactionResourceExtensionServiceImpl.convertCustomerTransactionRequestVo | 高 |
| BR-EXP-032 | **台账调用签名**：调台账扣豆/查普通豆余额均以 MD5(`{callerId}_{businessId}_{pin}_{key}`) 转小写作为 signature。 | TransactionResourceExtensionServiceImpl.convertCustomerTransactionRequestVo / convertCustomerBalanceRequestVo；MD5Util.toMD5 | 高 |
| BR-EXP-035 | **扣除任务大额优先**：扣除任务每页用 queryForLatestList 按 expire_beans 倒序取「最新第一页」处理（处理后状态翻转，避免深分页），大额过期用户优先扣除。 | UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansHandler；UserYearBalanceService.queryUserYearBalanceLatestList；UserYearBalanceMapper.queryForLatestList | 高 |
| BR-EXP-036 | **扣除任务入口状态过滤 + 跨年取数**：扣除任务只处理状态=「计算最后一个月支出成功」(5) 的记录（yearOffset=0 时改取状态=1）；目标年 lastYear = 当前年+yearOffset，且当月为 1 月(Calendar.MONTH==0)时再减 1 年（跨年处理上一过期年）。 | UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansTask / deductUserExpireBeansHandler | 高 |

## 过期豆实时查询（SOA）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-EXP-015 | **实时查询分支**：找不到积分类型枚举→返回0；yearOffset=0→直接返回台账当年普通豆余额；过期信息状态为「无过期京豆」(9) 或年底余额=0→返回0；否则过期数 = 年底余额 + 年度支出(截止上月底) + 当月支出，结果<0 返回0。 | JingBeanExpireBeansQueryServiceImpl.queryPointsExpire | 高 |
| BR-EXP-016 | **实时查询1月特例**：仅当月==1月且过期信息表无数据(或余额计算失败态)时，实时查台账算年底余额；且 yearOffset>=-1 时 1 月的年度支出按 0 计（年底余额任务尚在跑）。 | JingBeanExpireBeansQueryServiceImpl.queryUserYearBalanceBeans / queryUserYearStatisticsExpend | 高 |
| BR-EXP-031 | **过期信息缓存与降级**：过期信息(user_year_balance)缓存 JimDB，TTL 20 天；jimDBLowerSwitch 开时不走缓存直查库（且查库后也不回写缓存）；查库无数据时缓存空串(STRING_NULL)防穿透，命中空串直接返回 null。 | JingBeanExpireBeansQueryServiceImpl.getUserYearBalanceEntity；RedisPrefixEnums.REDIS_PREFIX_ENUMS_USER_YEAR_BALANCE_ENTITY；DuccConfig.isJimDBLowerSwitch | 高 |

## 过期提醒推送（APP Push + 短信）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-EXP-017 | **APP推送阈值文案分档**：过期数 < appPushThreshold(默认500) 用小额文案模板(textPlanId_small)，否则用大额文案模板(textPlanId_big)；消息含 invalidTime(默认有效期6天) 与去重 taskId=`year_expire_push_{当天}_{pin}`。 | ExpireBeansPushMessageServiceImpl.buildNewExpireBeansAppMsg；DuccConfig.getAppPushThreshold | 高 |
| BR-EXP-018 | **短信区间命中才发**：过期数须落入某配置区间 (minNum, maxNum] 才发短信，并取该区间的模板ID(taskPlanId)；未命中状态置「无需推送-未命中区间」(4)。区间配置只读自 jingBeanJpos 库 configuration 表。 | ConfigurationServiceImpl.checkSmsPushThreshold / getTaskPlanIdByExpireBean；ExpireBeansPushMessageServiceImpl.pushSMSMessage | 高 |
| BR-EXP-019 | **推送去重(按周期)**：APP/短信各用 SETNX+EX 去重锁，TTL = duringDays(默认3) × 86400 + 随机(≤30分钟)防 key 集中过期；锁已存在则跳过本次推送；imitatePushSwitch(模拟推送)开时不加去重锁。 | ExpireBeansPushMessageServiceImpl.pushAppMessage / pushSMSMessage；DuccConfig.getDuringDays；RedisPrefixEnums | 高 |
| BR-EXP-020 | **推送前置校验**：过期数<=0 不推（删锁）；用户京豆总余额<=0 不推（删锁，状态置「无需推送-余额为0」(3)）；余额<过期数仅告警仍正常推。 | ExpireBeansPushMessageServiceImpl.pushAppMessage / pushSMSMessage / beanBalance | 高 |
| BR-EXP-021 | **推送合并营销豆过期(开关控)**：marketingExpiresSwitch(默认开) 开时，推送用过期数 = 普通豆过期数 + 台账「从当前时刻到当年底」窗口内、到期日为 12-31 当天(isLastDay)的营销豆过期额合计；**仅影响推送口径，不影响扣豆**。 | ExpireBeansPushMessageServiceImpl.getUserExpireBeans；MarketingResourceService.marketingExpiresBeansList；DuccConfig.isMarketingExpiresSwitch | 高 |
| BR-EXP-022 | **推送重试上限3次**：APP/短信重试任务 retryNum>=3 不再重试；重试成功后 retryNum+1 并置推送成功态。 | ExpireBeansPushMessageServiceImpl.retryPushAppMessage / retryPushSMSMessage | 高 |
| BR-EXP-023 | **白天推送夜间静默**：APP 与短信推送任务均在 appPushStartHour(8)~appPushEndHour(20) 区间内执行，区间外线程 sleep 30s 再判。注：短信任务也复用 appPush 时段（DuccConfig 虽有 smsPushStartHour/EndHour 但未被短信任务引用）。 | UserExpireBeansAppPushTaskServiceImpl.pushMsgHandler；UserExpireBeansSMSPushTaskServiceImpl.pushMsgHandler；DuccConfig.getAppPushStartHour / getAppPushEndHour | 高 |
| BR-EXP-024 | **短信JSF超时不二次推**：发短信 RPC 抛 RpcException 且 message 含「JSF-22110」(超时) 时，视为发送成功(SEND_SUCCESS)直接返回，避免重复发短信；其余异常照常抛出。 | UserInfoServiceImpl.sendTemplateMessage | 高 |
| BR-EXP-037 | **推送任务入口状态过滤**：APP/短信推送任务只处理过期信息状态 ∈ {计算年度收支成功(3)、计算年度收支失败(4)、计算最后一个月支出成功(5)、计算最后一个月支出失败(6)、总代用户(10)} 的记录（按表分页遍历）。 | UserExpireBeansAppPushTaskServiceImpl.pushMsgHandler；UserExpireBeansSMSPushTaskServiceImpl.pushMsgHandler | 高 |

## 对账校验（仅告警，不阻断主流程）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-EXP-038 | **年度收支对比对账(开关控)**：contrastStatisticsSwitch(默认关) 开时，在年度/12月支出计算过程中将本地算出的收入/支出与月度统计服务逐月合计对比，不一致(含统计为空但本地非0)发业务告警；仅告警，不改过期数也不阻断计算。 | UserYearStatisticsCalcHandler.contrastUserYearStatistics；DuccConfig.isContrastStatisticsSwitch | 高 |
| BR-EXP-039 | **过期数 vs 余额对账**：余额对账任务逐用户比较实时过期数与台账普通豆余额，过期数>余额则发业务告警；负账户(余额<0)跳过不对比。 | UserBalanceContrastTaskServiceImpl.contrastHandler；UserYearStatisticsCalcHandler.contrastBalance | 高 |
| BR-EXP-040 | **全量支出对比对账任务**：独立对账任务按表批量驱动逐用户重算支出并与月度统计对比告警；按 endMonth(1-11) 触发，endMonth==12月(0)时跳过(由12月任务对账)，yearOffset=0 时支出起始年=过期年本身。 | UserAllExpendContrastTaskServiceImpl.contrastTask / contrastHandler；UserYearStatisticsCalcHandler.contrastExpend | 高 |

## 分库分表 / 调度 / 限流

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-EXP-025 | **分库分表路由公式**：dbIndex = abs(hash) % (dbNum×tableNum) / tableNum + 1；tableIndex = abs(hash) % tableNum + 1；useLowCase=true 的积分类型路由前 pin 转小写（主站 useLowCase=false 不转）。主站 dbNum=24 × tableNum=200。 | PinUtil.getDbIndex / getTableIndex / inCurrentDB；PointsTypeEnums | 高 |
| BR-EXP-029 | **任务手动触发双闸**：所有 HTTP 任务入口须 token 校验通过 + DUCC manualSwitch=true(默认false) 才执行，否则返回 "token is error" / "manualSwitch is closed"。 | PointsExpireHandlerController(各 executeTask*)；PointsTypeEnumsUtil.checkToken；DuccConfig.getManualSwitch | 高 |
| BR-EXP-030 | **限流并发**：每页处理用 RateLimiter(令牌数 rateLimiterNum 默认1000) 逐条 acquire + 线程池 submit + CountDownLatch await 等全部完成再翻页。 | UserExpireBeansDeductTaskServiceImpl / *PushTaskServiceImpl / *ContrastTaskServiceImpl；DuccConfig.getRateLimiterNum | 高 |
| BR-EXP-041 | **分片调度跳过空片**：继承 AbstractTaskService 的定时任务入口先判 taskShardId<=0 直接 return，由调度平台 coupon-worker-platform 按分片触发。 | UserExpireBeansDeductTaskServiceImpl.executeTask（及各 *TaskServiceImpl.executeTask） | 高 |
| BR-EXP-042 | **失败重试任务按失败态重驱**：四类计算/扣除重试任务各只捞对应失败态再跑一遍——重算年底余额取状态=2(计算年底余额失败)、重算最后月支出取状态=6(计算最后月支出失败)、重算年度收支取状态∈{1(余额成功),4(收支失败)}、重扣取状态=8(扣除失败)；APP/短信重试任务则按推送日志 retryNum<3 重发(BR-EXP-022)。 | UserYearBalanceBeansRetryCalcTaskServiceImpl；UserYearStatisticsLastMonthRetryCalcTaskServiceImpl；UserYearStatisticsRetryCalcTaskServiceImpl；UserExpireBeansRetryDeductTaskServiceImpl | 高 |
| BR-EXP-043 | **过期信息清理(运维)**：管理后台可按年/按积分类型/按表删除年底过期信息记录(user_year_balance)，仅 token 校验（不受 manualSwitch 控制），用于补跑/纠错前清场。 | PointsExpireDelController.delUserYearBalanceBeansAll / delUserYearBalanceBeansByPointsType / delUserYearBalanceBeans；UserYearBalanceService.deleteByYear | 高 |

---

## 跨应用一致性提示（供 finance 域注册表 / review 裁决）

- **过期 SN 口径与 marketingbeans 不一致（需裁决）**：本仓扣豆 SN = `points_expire_{site}_{tenantId}_{pointsType}_{year}_{pin}`（TransactionResourceExtensionServiceImpl.convertCustomerTransactionRequestVo），而 marketingbeans/data-model.md BR-BAL-012 记普通豆过期 SN = `jposexpire_{year}_{pin}`。二者分属不同过期执行路径/积分体系，幂等键不同；建议 finance 域交叉校验「普通豆次年底过期」在两域是否为同一执行链路，避免重复扣或漏扣。
- **"次年底过期 + FIFO 聚合"双真相源**：本仓 BR-EXP-001~005（过期公式 + 三库聚合 + 去重 + commonAmount 口径）是该规则的**最精确代码真相源**；marketingbeans BR-BAL-012 是发放侧 endTime 设定 + 概要过期公式。两者互补，应保持口径一致（"上年结余次年底过期，当年新发当年不过期"）。
- **京豆主站积分类型口径**：主站枚举 site=301 / tenantId=1024 / **pointsType=0** / yearOffset=-1 / historyBackup=true / useLowCase=false。两类主站特判判定口径**不同**：过期文案带年份(BR-EXP-028) 只判 site=301；防超扣补偿(BR-EXP-011) 同时判 site=301 且 pointsType=0。下游若引用主站积分类型需对齐此口径。
