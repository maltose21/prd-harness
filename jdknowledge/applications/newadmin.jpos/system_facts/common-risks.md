# newadmin.jpos common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `ActivityServiceImpl.updateActivityApplicantAsync`：后台和财务侧信息可能短暂不一致，PRD 需写最终一致性。
- `ActivityConfigAction.checkUpdateExpiredSmsConfig`：短信配置有校验，不符合口径不能保存。
- `ActivityAction.updateActivityRulesisConfirm`：规则确认参数编辑会影响活动生效，需保留审核/确认动作。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次4-newadmin.jpos]

- TRD-2025-Q2-27风险：重复pin只应在DMS定向上传指定入口放开，误改通用validationPinListEnhance会影响其他文件上传场景。
- TRD-2025-Q2-27风险：重复pin若未聚合，activity_rules_items唯一约束和worker逐条发扣豆会出现数据覆盖或重复处理。
- TRD-2026-H1-21风险：MKT子任务和费效字段来自外部项目管控接口，接口无数据时前端不得凭mktId伪造费效。
- TRD-2026-H1-10风险：查询优化仅涉及查询功能增量，PRD不得写成资金写入链路或新的幂等改造。
- TRD-2025-Q1-24风险：只完成工单受理不等于已完成敏感API鉴权，需保留权限系统接入验收项。

## [代码同步2026-12-08-newadmin.jpos]

- [newadmin.jpos-R030] `TargetIssueSubmitTokenHelper.tryAcquire`：定向发豆三层提交防重：submitToken 通过 JIMDB incr+600s TTL 仅首次放行且异常 fail-closed；applyNo=JS-yyyyMMdd-5 位日序列、序列异常即拒；活动锁默认 10s、抢锁失败即拒、释放前比对 value。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueSubmitTokenHelper.java:55#TargetIssueSubmitTokenHelper.tryAcquire；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueApplyNoGenerator.java:45#TargetIssueApplyNoGenerator.generate；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueActivityLockHelper.java:52#TargetIssueActivityLockHelper.tryLock/unlock,last_verified:2026-12-08)。
