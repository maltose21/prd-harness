# newsoa.jpos business-rules

> 每条规则锚点均来自 `~/jd-repos/newsoa.jpos` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [newsoa.jpos-R001] `JingBeanRpcManagerServiceImpl.deduct`：扣除京豆由 SOA 服务处理，调用方需区分扣除和发放(last_verified:2026-11-02)。
- [newsoa.jpos-R002] `JingBeanRpcManagerServiceImpl.enforceConsume`：强制消费有独立方法，权限和适用场景需单列(last_verified:2026-11-02)。
- [newsoa.jpos-R003] `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚走独立方法，逆向必须关联原交易(last_verified:2026-11-02)。
- [newsoa.jpos-R004] `JingBeanExpireQueryRpcServiceImpl.queryExpirePoints`：过期豆查询覆盖营销豆和普通豆(last_verified:2026-11-02)。
- [newsoa.jpos-R005] `JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints`：普通豆过期数有单独查询，合并展示要说明口径(last_verified:2026-11-02)。
- [newsoa.jpos-R006] `JpeasTaskServiceBaseService.ruleFilter`：任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次4-newsoa.jpos]

- [newsoa.jpos-R007] `ActivityRuleMapper`：DMS重复pin上传后，activity_rules_items仍以arid+itype+strings控制同一活动规则下单pin唯一，重复发放数量写入聚合上下文(来源:TRD-2025-Q2-27-DMS重复pin上传,代码已验证ActivityRuleMapper,last_verified:2026-09-06)。
- [newsoa.jpos-R008] `RepeatPinTargetJpeasTasks.repeatPinDetailList`：worker处理含repeatPinDetailList的数据时需逐条发扣豆，不能把重复pin聚合后直接丢失明细(来源:TRD-2025-Q2-27-DMS重复用户需求,代码已验证RepeatPinTargetJpeasTasks,last_verified:2026-09-06)。
- [newsoa.jpos-R009] `ActivityCostBelong`：豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据(来源:TRD-2025-Q1-06-豆池成本4级,代码已验证ActivityCostBelong,last_verified:2026-09-06)。
- [newsoa.jpos-R010] TRD-2026-H1-17规则：科技收款公司主体从硬编码调整为DUCC配置，主体变更不再要求代码发布但需配置校验和回滚预案(来源:TRD-2026-H1-17-科技主体,last_verified:2026-09-06)。
- [newsoa.jpos-R011] TRD-2026-H1-15规则：活动配置简化不新增接口协议和DDL，库存缓存由活动创建链路同步刷新，并新增库存初始化告警任务(来源:TRD-2026-H1-15-活动配置简化,last_verified:2026-09-06)。

## [代码同步2026-11-newsoa.jpos]

- [newsoa.jpos-R012] `JpeasTargetTaskServiceImpl.doJpeasTaskJob`：定向投放任务按活动维度加 Jimdb 分布式锁（key=target_task_lock_key:{活动id}，持锁半小时过期兜底，处理完即释放），同一活动同一时刻只允许一台机器处理；多机部署下不能假设任务只会被单机执行，PRD 涉及定向投放批处理时需说明防重口径(last_verified:2026-11-02)。
- [newsoa.jpos-R013] `JpeasTartgetAccountTaskService.deductJpeas`：定向活动强制扣豆前先查询用户京豆账户余额，期望扣豆数超过余额时按实际余额扣除而非失败；扣豆任务涉及余额口径时需按"扣到零为止"而非"全额或失败"表述(last_verified:2026-11-02)。
- [newsoa.jpos-R014] `JpeasTartgetAccountTaskService.awardJpeas`：定向活动京豆发放/扣除的幂等唯一标识按"操作类型前缀+活动id+pin+业务单号bill1/bill2（存在时）"拼装，京豆台账以此作为幂等 key，同一标识只发放/扣除一次；活动允许 pin 重复时幂等粒度需带上业务单号，PRD 涉及重复发放诉求时以该标识口径为准；本次增量：保留存量 target_award_ 前缀规则，补充新批次：applyNo 非空时 SN=activityId_applyNo_pin，再按非空顺序追加 remark1/remark2，不带 target_award_ 前缀；空白后缀不拼接。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309#JpeasTartgetAccountTaskService.buildTargetAwardSn,last_verified:2026-12-08)。
- [newsoa.jpos-R015] `JingBeanAllServiceImpl.jingBeanAward`：京豆发放/强制扣除遇到台账"重复赠送"响应（REPEAT/0004）时按成功处理，不触发失败重试与告警；PRD 中重复发扣场景的对账口径应把"重复请求"与"首次成功"同视为终态成功(last_verified:2026-11-02)。

## [代码同步2026-12-08-newsoa.jpos]

- [newsoa.jpos-R023] `JpeasTartgetAccountTaskService.awardJpeas`：新批次发豆执行成功或 REPEAT 后回写明细成功；明确业务失败写 FAIL+failReason 并结束任务，系统异常不落终态保留下轮重试；回写失败也保留任务，依赖 SN 防重复发豆。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:212#JpeasTartgetAccountTaskService.awardJpeas,last_verified:2026-12-08)。
