# jpos.work 业务规则（权威正文，代码真相层）

> 本文件为 BR 权威副本（jobs 域 jpos.work 仓库）。domains/finance 注册表如需引用，指向此处。
> 全部规则已对 ~/jd-repos/jpos.work 源码二次核验；锚点列为 ClassName.method（无行号，源码内部引用）。
> BR ID 采用本应用专属前缀 **BR-JPW-**（jpos.work），避免与 BR-INC/CSM/BAL/POP/ACT 冲突。
> 包名为 com.jd.jpos.work（非 com.jd.jposwork）。任务状态码：0=未完成 / 1=锁定 / 2=成功 / 3=失败（Constants.TASK_STATUS_*，3 已定义但豆池扣减流程未用，见 BR-JPW-04）。
> 校验日期：2026-06-29。重试上限常量（TASK_CONFIG_DEFAULT_RETRYCOUNT=6 等）确认为死常量，无引用——失败任务确实无熔断，仅退避。

## 一、豆池扣减同步（主流程）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------|--------|
| BR-JPW-01 | 豆池扣减按"加锁→执行(扣减)→回写"标准三步逐条串行处理；加锁失败则跳过该条进入下一条，三步互不并发 | WorkerThread.run；BusinessTaskBizServiceImpl.lock/process/finshed | 高 |
| BR-JPW-02 | 加锁=乐观锁：仅当任务处于"未完成(0)"且 id+pin 匹配时才能置为"锁定(1)"，更新行数>0 视为抢锁成功；加锁不累加执行次数 | BusinessTaskDaoImpl.updateBusinessTaskLock；BusinessTaskMapper.updateBusinessTaskLock | 高 |
| BR-JPW-03 | 扣减成功回写：状态 1→2 且执行次数 businessCount+1，条件需锁定(1)+id+pin 匹配 | BusinessTaskDaoImpl.updataBusinessTaskSucc；BusinessTaskMapper.updateBusinessTaskSucc | 高 |
| BR-JPW-04 | 扣减失败回写：状态回到"未完成(0)"而非"失败(3)"（failStatus=TASK_STATUS_UNFINISHED），且 businessCount+1，使任务下轮可重新拾取；3 失败态在本流程从不写入 | BusinessTaskDaoImpl.updateBusinessTaskFail | 高 |
| BR-JPW-05 | 失败退避：回写失败时把更新时间推后 businessCount×3 分钟，重试次数越多下次被拾取越晚；无重试上限熔断（重试上限常量为死代码） | BusinessTaskDaoImpl.updateBusinessTaskFail | 高 |
| BR-JPW-06 | 扣减门控：扣减前取豆池 poolManage（先缓存后库）；标志≠1 不扣减直接返回成功；库里查不到该豆池(poolManage null)也返回成功不报错 | BusinessAccountsServiceImpl.subtractBusinessAmount | 高 |
| BR-JPW-07 | poolManage 缓存有效期 5 小时（18000 秒），写入即 setEx | Constants.TIME_CACHE_BUSINESS_POOLMANAGE；JimdbServiceImpl.writeJimdb | 高 |
| BR-JPW-08 | 豆池余额扣减只做减法落库：balance=balance-金额 并刷新更新时间；**无余额下限校验，可扣成负**（负值由比对/标记链路兜底） | BusinessAccountsMapper.subtractBusinessAmount | 高 |
| BR-JPW-09 | 待处理任务查询：状态=0，按 id 倒序，单次最多取 500 条；查询无 pin 条件（按状态全表取） | BusinessTaskMapper.findBusinessTask；splitConfig businessTask.count=500 | 高 |
| BR-JPW-10 | 主扣减每批 200 条投线程池（syncBusinessBalancePool）并行处理 | BusinessTaskSchedule.execute；splitConfig businessTask.split=200 | 高 |
| BR-JPW-11 | 主扣减调度频率每 10 秒一次，台账分库各一实例（schedule1/2，jingbean.db.num=2） | spring-worker-schedule.xml；businessTask.execute.cron=0/10 | 高 |

## 二、任务生命周期（解锁重置 / 清理）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|--------|--------|
| BR-JPW-12 | 锁定超时判定：状态=1 且更新时间早于"当前-10 分钟"的任务视为卡死，按 id 倒序单次取 10 条 | BusinessTaskDaoImpl.findBusinessTaskFail；splitConfig businessTaskUnlock.beforeMinute=-10/count=10 | 高 |
| BR-JPW-13 | 解锁重置=状态 1→0 且 id+pin 匹配，使超时任务回到待处理重试 | BusinessTaskDaoImpl.resetBusinessFailTask；BusinessTaskBizUnlockServiceImpl.process | 高 |
| BR-JPW-14 | 解锁重置、成功删除调度配置 cron=0/600 秒；因 0/600 步长超出秒位 0-59 范围，实际仅匹配每分钟第0秒，**每 1 分钟执行一次**（非10分钟，原断言为误读）；停用的 sendMQ 管道同写 0/600 但已注释 | spring-worker-schedule.xml；businessTaskUnlock/Delete.execute.cron=0/600 | 高 |
| BR-JPW-15 | 成功任务删除：删除条件=状态 2 且 id+pin 匹配；查询=状态 2 按 id 倒序单次 1000 条（findBusinessTaskSucc 中状态值硬编码 2，无 pin 过滤） | BusinessTaskDaoImpl.delBusinessTaskById/findBusinessTaskSucc；splitConfig deleteTask.count=1000 | 高 |

## 三、调度与并发（分布式单机锁）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|--------|--------|
| BR-JPW-16 | 分布式单机锁：抢锁 key=固定前缀+调度 bean 名，值=本机 IPv4，SETNX 带过期；抢不到直接跳过本轮 | AbstractSchedule.go；Constants.CACHE_ABSTRACT_SCHEDULE_KEY | 高 |
| BR-JPW-17 | 锁释放须校验：执行完后重读锁值，仅当仍等于本机 IP 才删除，避免误删他机锁 | AbstractSchedule.go | 高 |
| BR-JPW-18 | 分布式锁默认过期 60 秒，可由 DUCC 配置 cacheAbstractScheduleTime 覆盖 | DuccConfig.cacheAbstractScheduleTime | 高 |
| BR-JPW-19 | 任务总开关：每个调度有 flag（默认开），关闭则整轮跳过；运维工具控制器 switchWorker 仅支持切换 BusinessTaskDeleteSchedule 的 flag（仅该类型可经接口动态开关） | AbstractSchedule.go/isFlag；ToolController.switchWorker | 中 |

## 四、豆池余额-缓存比对与修复

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|--------|--------|
| BR-JPW-20 | 跨分库在途判定（注意返回值语义反直觉）：循环 1..jingbean.db.num(=2) 各分库查该豆池有无任务；**全部库都无任务才返回 true(=可继续比对/覆盖)；任一库有任务或查询异常则返回 false(=有在途/跳过)**。调用方据 false 跳过本条 | BusinessTaskDaoFactory.checkBusinessTaskExist | 高 |
| BR-JPW-21 | 比对范围：仅 poolManage=1 且 forceBalance=1 的豆池，且仅最近 N 天有更新（compareBusinessBalanceLastDays 默认 2 天） | BusinessAccountsMapper.queryCompareBusinessAccount；DuccConfig.compareBusinessBalanceLastDays | 高 |
| BR-JPW-22 | 比对分页：每页 1000 条，按 id 升序游标(startId)翻页直到取空；逐条投 comparePoolBalanceExecutor 并发，CountDownLatch 等齐再翻页 | CompareBusinessBalanceServiceImpl.compareBusinessBalance | 高 |
| BR-JPW-23 | 比对前置闸：先检查该豆池有无在途扣减任务，有任务则跳过本条比对（避免误判） | CompareBusinessBalanceServiceImpl.handleCompare | 高 |
| BR-JPW-24 | 比对结果三分支：①缓存缺失→仅记 error 日志并异步发比对 MQ（不发 UMP 业务报警）；②库≠缓存→发 UMP 业务报警(businessAlarm)并异步发比对 MQ；③相等→仅记 info 日志 | CompareBusinessBalanceServiceImpl.handleCompare | 高 |
| BR-JPW-25 | 比对调度频率每 10 秒一次 | compareBusinessBalance.execute.cron=0/10 | 高 |
| BR-JPW-26 | 比对 MQ 发送带重试上限 5 次（MAX_ERROR_TRIES），异步线程池(mqExecutor)发送，成功即跳出 | MarketMqProducer.sendPoolCompareMessage | 高 |
| BR-JPW-27 | 比对 MQ 消费闸1：存在负豆池标记(POOL_BALANCE_NEVIGATE_PREFIX)则跳过不处理 | PoolCompareListener.handleCompareMessage | 高 |
| BR-JPW-28 | 比对 MQ 消费闸2：仍有在途任务则抛 RuntimeException 等下次重试（不覆盖缓存） | PoolCompareListener.handleCompareMessage；BusinessTaskDaoFactory.checkBusinessTaskExist | 高 |
| BR-JPW-29 | 缓存覆盖：库余额≠缓存时用库值覆盖缓存（永久有效，无 TTL）并业务报警；相等不覆盖 | PoolCompareListener.handleCompareMessage | 高 |
| BR-JPW-30 | 负豆池标记：库余额≤0 时打标记，有效期 10 分钟(60×10)；相等且≤0 也打标记，期间被闸1拦截不再处理 | PoolCompareListener.handleCompareMessage | 高 |

## 五、豆池阈值实时报警（BinLake binlog 消费）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|--------|--------|
| BR-JPW-31 | 触发条件：监听豆池表 binlog，逐行取 after 列，仅当余额 ≤ 该豆池报警线(AlarmBalance) 才报警（balance>alarmBalance 跳过） | BusinessAccountsBinLakeListener.handleMessage | 高 |
| BR-JPW-32 | 报警频控：同池 30 分钟内最多报一次（默认 beanPoolAlarmLimitSecond=30×60），Caffeine 本地缓存+JIMDB 双层去重，命中任一层即跳过 | BusinessAccountsBinLakeListener.handleMessage；DuccConfig.beanPoolAlarmLimitSecond | 高 |
| BR-JPW-33 | 报警总开关：beanPoolAlarmSwitch 关闭(默认 false)则逐行丢弃 binlog，不报警 | BusinessAccountsBinLakeListener.handleMessage；DuccConfig.beanPoolAlarmSwitch | 高 |
| BR-JPW-34 | POP 过滤：emailSendFilterPopCreated 开启(默认 true)时，一级类目(Type)命中 popFirstBizCategoryIds 的豆池变更直接跳过不报警 | BusinessAccountsBinLakeListener.handleMessage；DuccConfig.emailSendFilterPopCreated/popFirstBizCategoryIds | 高 |
| BR-JPW-55 | 报警出口：命中报警条件后调用京豆 ERP 报警服务发阈值报警邮件，传入豆池 id/余额/报警线 | BusinessAccountsBinLakeListener.handleMessage；ActivityAlarmService.beanPoolThresholdAlarm | 高 |

## 六、发放阈值/可用天数预警（双策略）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|--------|--------|
| BR-JPW-35 | 策略1：余额 ≤ 用户配置阈值(thresholdNum≥余额)即报警，原因码=1(低于用户设置余额)；发放阈值预警调度每天 10 点、15 点各跑一次(activityWarn.cron=0 0 10,15) | WarningActivityService.doWarningActivityService；ActivityAlarmLogReason.BALANCE；activityWarn.cron=0 0 10,15 | 高 |
| BR-JPW-36 | 策略2：余额>阈值时按近 N 天日均发豆估算可用天数，可用天数≤安全天数则报警，原因码=2(低于安全天数) | WarningActivityService.doWarningActivityService/isCanUseDaySafe；ActivityAlarmLogReason.SAFE_DAY | 高 |
| BR-JPW-37 | 可用天数=剩余豆量÷日均发豆数(整除舍尾)；安全=可用天数>安全天数(beanCanUseDaySafe 默认3)；评估跨度 beanCanUseDaySafeTimeSpan 默认30天 | WarningActivityService.isCanUseDaySafe；DuccConfig.beanCanUseDaySafe/beanCanUseDaySafeTimeSpan | 高 |
| BR-JPW-38 | 安全天数评估降级：beanCanUseDaySafeDegrade=1 时直接判安全、跳过评估（默认0不降级） | WarningActivityService.isCanUseDaySafe；DuccConfig.beanCanUseDaySafeDegrade | 高 |
| BR-JPW-39 | 评估豁免(任一即判安全)：白名单豆池(逗号分隔)、POP 一级类目豆池、看板返空(近期未发)、日均=0 | WarningActivityService.isCanUseDaySafe | 高 |
| BR-JPW-40 | 阈值报警表三段式：执行前全表重置 status=0→命中报警 status=1 且 times+1(已有则 update，无则 insert)→执行后删除仍为 0 的记录 | WarningActivityService.doWarningActivityService；ActivityThresholdWarning.resetWarningStatus/updateWarningStatus/deleteByStatus | 高 |
| BR-JPW-41 | 发送渠道：邮件(申请人+关注人+管理员) + 咚咚(申请人+关注人 ERP) 双通道同时发 | WarningActivityService.sendWarnMsg | 高 |
| BR-JPW-42 | 报警留痕：每次报警调用看板接口写报警日志(含余额/阈值/可用天数/原因)，调用失败抛异常 | WarningActivityService.saveAlarmLog；JposBoardService.addActivityAlarmLog | 高 |
| BR-JPW-43 | 阈值预警日报：每天16点汇总报警态(status=1)活动成 HTML 表格邮件(发管理员)；无活动则不发；含申请人四级部门 | WarningActivityService.doWarningActivityDailyService；activityWarnDaily.cron=0 0 16 | 高 |
| BR-JPW-44 | POP 余额比率预警：余额×100 ≤ 总额×比率(默认20)才计入；命中则 Excel 附件邮件给管理员；调度每天 10:30/15:30 各跑一次(activityBalanceWarn.cron=0 30 10,15)，受 activityBalanceWarnTaskSwitch 开关(默认true)在 Schedule.execute 控制 | WarningActivityService.doWarningActivityBalanceService；ActivityBalanceWarnTaskSchedule.execute；DuccConfig.businessAccountsBalanceAlarmRatio/activityBalanceWarnTaskSwitch | 高 |
| BR-JPW-45 | 临近阈值状态：余额≤阈值置 near_type=1，否则=0，仅状态变化才落库；每小时一次 | WarningActivityService.updateActivityNearType；activityNearType.cron=0 0 0/1 | 高 |
| BR-JPW-51 | 豆池余额取数(活动任务用)：先读豆池余额缓存(BEAN_POOL_BALANCE_LOCK 默认60秒)，未命中查库并回填 | WarningActivityService.queryPoolInfo；RedisObjectType.BEAN_POOL_BALANCE_LOCK | 高 |
| BR-JPW-56 | 报警前更新时间闸：豆池更新时间为空恒报警；否则仅当(当前-更新时间)天数 < beanPoolAlarmInterval(默认10000天，异常兜底发) 才进入预警，过久未更新的豆池静默 | WarningActivityService.isAlarm；DuccConfig.beanPoolAlarmInterval | 高 |

## 七、活动到期治理（临期提醒 / 自动停止）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|--------|--------|
| BR-JPW-46 | 临期提醒口径：取进行中且 end_date 在"未来 expiredNum 天内且>今天"的活动(范围而非精确等于结束日)；邮件 expiredNum=1、咚咚 expiredNumDD=7；二者均每天10点 | ActivityExpiredService.doActivityExpiredService/doActivityExpiredErpService；ActivityMapper.queryActivityExpiredDaysList；activityExpired/Erp.cron=0 0 10 | 高 |
| BR-JPW-47 | 合并开关：mergeExpiredTaskWorkSwitch 开启(默认关)时咚咚任务里也补发临期邮件 | ActivityExpiredService.doActivityExpiredErpService；DuccConfig.mergeExpiredTaskWorkSwitch | 高 |
| BR-JPW-48 | 活动到期自动停止：每30秒扫进行中且超期活动(单批100)，仅 targetType 为空的活动才停止 | AutoStopActivityService.doAutoStopActivityService；activityAutoStop.cron=0/30 | 高 |
| BR-JPW-49 | 停止事务性：同一事务内把活动状态与活动规则状态一起置 FINISHED，保证一致 | AutoStopActivityService.doTransaction；ActivityDaoImpl.updateStatus/updateActivityRuleStatus | 高 |
| BR-JPW-50 | 超期判定差异：activity_type=1 有7天宽限(end_date+7天<now)，type=2 无宽限(end_date<now)，仅取进行中、按 id 倒序 | ActivityMapper.selectExpireActivity | 高 |
| BR-JPW-57 | 阈值/可用天数预警活动集查询统一排除 POP 一级类目并固定排除活动 id 523321，按 id 升序翻页(分页1000) | ActivityMapper.queryWarningActivityList | 高 |

## 八、基础设施（咚咚推送 / 停用管道）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|--------|--------|
| BR-JPW-52 | 咚咚推送先取 token：token 缓存15分钟，缺失则刷新(成功码 230031)；推送成功码 230070；批量收件人一次最多500 | PushMsgErpServiceImpl.pushMsg；RedisObjectType.PUSH_MSG_DD_ACCESS_TOKEN | 高 |
| BR-JPW-54 | 用户明细 MQ 管道：从 task 表取明细投京豆系统消息 MQ，发送成功后直接删除记录(非置成功态)；投递与删除两调度均在 spring-worker-schedule.xml 被注释停用 | SendMQServiceImpl.process/finshed；spring-worker-schedule.xml(sendMQSchedule/sendMQDeleteSchedule 已注释) | 高 |
| BR-JPW-58 | 收件人全局改写闸：所有咚咚推送(及邮件)发送前过 ReceiverReplaceUtil，当 sendAlarmReceiverConfig.on=true 时清空原收件人并整体替换为配置的测试 mails/erps 名单（默认 config 为空则不改写）——灰度/测试期会拦截真实收件人 | ReceiverReplaceUtil.replaceReceiver；DuccConfig.sendAlarmReceiverConfig | 高 |

---

## 跨域交叉核对建议（非本仓规则，备查）

- business_task 状态机（BR-JPW-01~05，尤其 BR-JPW-04 失败回退 0 而非 3、无重试上限熔断）建议与账户/发放域（jifen-soa/marketingbeans）的"发豆扣减"规则交叉核对一致性——本仓只执行任务，任务产生规则不在本仓。
- businessaccounts 的 is_marketing / marketing_effective_days 佐证"普通豆与营销豆同库记账、规则分治"，与既有知识库结论一致；本仓不涉及营销豆有效期/分桶算法（在账户/发放域）。
- Constants 中 TASK_CONFIG_DEFAULT_RETRYCOUNT/RETRYCOUNT_2_START/END 为死常量（无引用），勿据此误判存在熔断逻辑。
