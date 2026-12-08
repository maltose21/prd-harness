# newsoa.jpos system_facts

> P2 已从 `~/jd-repos/newsoa.jpos` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `jobs`
- source_path: `~/jd-repos/newsoa.jpos`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次4-newsoa.jpos]

- TRD-批次4覆盖O域后端/配置：类目接口切换、成本四级、重复pin规则持久化、类目缓存订阅、科技主体DUCC化和活动配置简化。
- TRD-2025旧文中能在newsoa.jpos定位到activity_rules_items、ActivityRuleMapper、ActivityCostBelong等模型的内容已入正文。
- TRD-2025类目订阅文档只沉淀类目接口切换与缓存同步业务边界，具体执行仓按报告待复核。
- TRD-2026-H1-17科技主体从硬编码改为DUCC配置，本目录只记录后端配置事实，不扩展为财务结算规则。
- TRD-2026-H1-15配置简化未声明接口/DDL变更，事实侧只沉淀库存缓存、状态机、告警和幂等边界。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [newsoa.jpos-R001] | 扣除京豆由 SOA 服务处理，调用方需区分扣除和发放 | business-rules.md#业务规则要点 | JingBeanRpcManagerServiceImpl.deduct | 2026-11-02 |
| [newsoa.jpos-R002] | 强制消费有独立方法，权限和适用场景需单列 | business-rules.md#业务规则要点 | JingBeanRpcManagerServiceImpl.enforceConsume | 2026-11-02 |
| [newsoa.jpos-R003] | 回滚走独立方法，逆向必须关联原交易 | business-rules.md#业务规则要点 | JingBeanRpcManagerServiceImpl.rollbackeBeans | 2026-11-02 |
| [newsoa.jpos-R004] | 过期豆查询覆盖营销豆和普通豆 | business-rules.md#业务规则要点 | JingBeanExpireQueryRpcServiceImpl.queryExpirePoints | 2026-11-02 |
| [newsoa.jpos-R005] | 普通豆过期数有单独查询，合并展示要说明口径 | business-rules.md#业务规则要点 | JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints | 2026-11-02 |
| [newsoa.jpos-R006] | 任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行 | business-rules.md#业务规则要点 | JpeasTaskServiceBaseService.ruleFilter | 2026-11-02 |
| [newsoa.jpos-R007] | DMS重复pin上传后，activity_rules_items仍以arid+itype+strings控制同一活动规则下单pin唯一，重复发放数量写入聚合上下文 | business-rules.md#TRD-批次4-newsoa.jpos | ActivityRuleMapper | 2026-09-06 |
| [newsoa.jpos-R008] | worker处理含repeatPinDetailList的数据时需逐条发扣豆，不能把重复pin聚合后直接丢失明细 | business-rules.md#TRD-批次4-newsoa.jpos | RepeatPinTargetJpeasTasks.repeatPinDetailList | 2026-09-06 |
| [newsoa.jpos-R009] | 豆池成本支持四级后，成本归属链路需要保留第四级部门字段并兼容老数据 | business-rules.md#TRD-批次4-newsoa.jpos | ActivityCostBelong | 2026-09-06 |
| [newsoa.jpos-R010] | TRD-2026-H1-17规则：科技收款公司主体从硬编码调整为DUCC配置，主体变更不再要求代 | business-rules.md#TRD-批次4-newsoa.jpos | [无代码锚点,业务规则] | 2026-09-06 |
| [newsoa.jpos-R011] | TRD-2026-H1-15规则：活动配置简化不新增接口协议和DDL，库存缓存由活动创建链路同步 | business-rules.md#TRD-批次4-newsoa.jpos | [无代码锚点,业务规则] | 2026-09-06 |
| [newsoa.jpos-R012] | 定向投放任务按活动加分布式锁防多机重复处理 | business-rules.md#代码同步2026-11-newsoa.jpos | JpeasTargetTaskServiceImpl.doJpeasTaskJob | 2026-11-02 |
| [newsoa.jpos-R013] | 定向强制扣豆先查余额，不足按实际余额扣除 | business-rules.md#代码同步2026-11-newsoa.jpos | JpeasTartgetAccountTaskService.deductJpeas | 2026-11-02 |
| [newsoa.jpos-R014] | 保留存量 target_award_ 前缀规则，补充新批次：applyNo 非空时 SN=activityId_applyNo_pin，再按非空顺序追加 remark1/remark2，不带 target_award_ 前缀；空白后缀不拼接。 | business-rules.md#代码同步2026-11-newsoa.jpos | JpeasTartgetAccountTaskService.awardJpeas | 2026-12-08 |
| [newsoa.jpos-R015] | 发放/强制扣除遇重复赠送响应视为成功不重试 | business-rules.md#代码同步2026-11-newsoa.jpos | JingBeanAllServiceImpl.jingBeanAward | 2026-11-02 |
| [newsoa.jpos-R016] | 原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl，并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原 FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 JoySkyUtil。 | events.md#代码同步2026-12-08-newsoa.jpos | JoySkyApprovalProcessListener.handleMsg | 2026-12-08 |
| [newsoa.jpos-R017] | 活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系，审批人按新旧部门差集同步申请人关系。 | events.md#代码同步2026-12-08-newsoa.jpos | ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage | 2026-12-08 |
| [newsoa.jpos-R018] | 权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人，并更新审批日志。 | events.md#代码同步2026-12-08-newsoa.jpos | PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus | 2026-12-08 |
| [newsoa.jpos-R019] | 用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID，未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0 点 cron，调度清单引用仍注释，不能认定自动任务已启用。 | events.md#代码同步2026-12-08-newsoa.jpos | UserStatusConverter.fromErpStatus | 2026-12-08 |
| [newsoa.jpos-R020] | 豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间，失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间，活动更新带 audit_status=0 CAS；非通过只更新活动审批状态。 | events.md#代码同步2026-12-08-newsoa.jpos | DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus | 2026-12-08 |
| [newsoa.jpos-R021] | 定向发豆审批回调按独立 processKey 精确分流，FINISH→通过+待执行，ROLLBACK/END→驳回+终止，CANCEL→取消+终止；主库按 processInstanceId 查批次，audit_status=0+status=0 CAS 防重，驳回原因最多 512 字符；成功后还更新活动主表审批状态。 | events.md#代码同步2026-12-08-newsoa.jpos | TargetIssueAuditCallbackServiceImpl.handleAuditCallback | 2026-12-08 |
| [newsoa.jpos-R022] | 定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止，校验通过按 1000 行游标生成 target_jpeas_task，context 写 targetType=AWARD、applyNo、issueReason 及两个备注。任务定义每分钟，但调度清单引用仍注释。 | events.md#代码同步2026-12-08-newsoa.jpos | TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch | 2026-12-08 |
| [newsoa.jpos-R023] | 新批次发豆执行成功或 REPEAT 后回写明细成功；明确业务失败写 FAIL+failReason 并结束任务，系统异常不落终态保留下轮重试；回写失败也保留任务，依赖 SN 防重复发豆。 | business-rules.md#代码同步2026-12-08-newsoa.jpos | JpeasTartgetAccountTaskService.awardJpeas | 2026-12-08 |
| [newsoa.jpos-R024] | 失败明细重试成功通过 issue_status=2→1 的 CAS 清失败原因并更新发生时间，随后重算批次成功/失败数，并仅对 status=3 已完成批次刷新冗余计数。 | events.md#代码同步2026-12-08-newsoa.jpos | JpeasTartgetAccountTaskService.writeBackIssueSuccess | 2026-12-08 |
| [newsoa.jpos-R025] | 定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；两者合计小于申请数则下轮，大于则数据异常待人工，等于才 CAS status=2→3 并写计数；任务定义每 10 分钟，但调度清单引用仍注释。 | events.md#代码同步2026-12-08-newsoa.jpos | TargetIssueReconcileServiceImpl.reconcileOneBatch | 2026-12-08 |
| [newsoa.jpos-R027] | JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录，并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器，不得把日志回写当成屏蔽生效。 | events.md#代码同步2026-12-08-newsoa.jpos | ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus | 2026-12-08 |
| [E001] | OrderStatus订单相关状态 | data-model.md#状态枚举 | OrderStatus | 2026-11-02 |
| [E002] | OrderSource订单相关状态 | data-model.md#状态枚举 | OrderSource | 2026-11-02 |
| [E003] | OrderRelation订单相关状态 | data-model.md#状态枚举 | OrderRelation | 2026-11-02 |
| [E004] | ExchangeJpeasStatus兑换京豆状态 | data-model.md#状态枚举 | ExchangeJpeasStatus | 2026-11-02 |
