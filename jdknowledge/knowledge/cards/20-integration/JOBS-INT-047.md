---
schema_version: 1
id: JOBS-INT-047
type: integration
title: newsoa.jpos · events · 代码同步2026-1…
domain: jobs
tags:
- events
- 代码同步2026-12-08-newsoa.jpos
- jobs
- newsoa.jpos:events#代码同步2026-12-08-newsoa.jpos
summary: '[代码同步2026-12-08-newsoa.jpos] - [newsoa.jpos-R017] ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage
  ：活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更…'
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:events#代码同步2026-12-08-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 21
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newsoa.jpos
  upstream: newsoa.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · events · 代码同步2026-1…

## 定义
[代码同步2026-12-08-newsoa.jpos] - [newsoa.jpos-R017] ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage ：活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更…

## 结构
#### [代码同步2026-12-08-newsoa.jpos]

- [newsoa.jpos-R017] `ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage`：活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系，审批人按新旧部门差集同步申请人关系。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityApplicantAuditStatusUpdateImpl.java:166#ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityRiskApprovalAuditStatusUpdateImpl.java:190#ActivityRiskApprovalAuditStatusUpdateImpl.getActivityRiskApprovalManage,last_verified:2026-12-08)。
- [newsoa.jpos-R018] `PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus`：权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人，并更新审批日志。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/PermissionCancelApprovalInstanceUpdateImpl.java:134#PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus,last_verified:2026-12-08)。
- [newsoa.jpos-R019] `UserStatusConverter.fromErpStatus`：用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID，未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0 点 cron，调度清单引用仍注释，不能认定自动任务已启用。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/convert/UserStatusConverter.java:26#UserStatusConverter.fromErpStatus；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/impl/UserStatusTaskServiceImpl.java:22#UserStatusTaskServiceImpl.syncUserStatus；newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:97#调度清单,last_verified:2026-12-08)。
- [newsoa.jpos-R020] `DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus`：豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间，失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间，活动更新带 audit_status=0 CAS；非通过只更新活动审批状态。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:119#DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus；newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/exchange/ActivityMapper.xml:796#ActivityMapper.updateActivityTime,last_verified:2026-12-08)。
- [newsoa.jpos-R021] `TargetIssueAuditCallbackServiceImpl.handleAuditCallback`：定向发豆审批回调按独立 processKey 精确分流，FINISH→通过+待执行，ROLLBACK/END→驳回+终止，CANCEL→取消+终止；主库按 processInstanceId 查批次，audit_status=0+status=0 CAS 防重，驳回原因最多 512 字符；成功后还更新活动主表审批状态。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:56#TargetIssueAuditCallbackServiceImpl.handleAuditCallback；newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyMapper.xml:76#TargetIssueApply.updateAuditResult,last_verified:2026-12-08)。
- [newsoa.jpos-R022] `TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch`：定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止，校验通过按 1000 行游标生成 target_jpeas_task，context 写 targetType=AWARD、applyNo、issueReason 及两个备注。任务定义每分钟，但调度清单引用仍注释。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:62#TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch；newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32#调度清单,last_verified:2026-12-08)。
- [newsoa.jpos-R024] `JpeasTartgetAccountTaskService.writeBackIssueSuccess`：失败明细重试成功通过 issue_status=2→1 的 CAS 清失败原因并更新发生时间，随后重算批次成功/失败数，并仅对 status=3 已完成批次刷新冗余计数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:342#JpeasTartgetAccountTaskService.writeBackIssueSuccess；newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyDetailMapper.xml:90#TargetIssueApplyDetail.markRetrySuccess,last_verified:2026-12-08)。
- [newsoa.jpos-R025] `TargetIssueReconcileServiceImpl.reconcileOneBatch`：定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；两者合计小于申请数则下轮，大于则数据异常待人工，等于才 CAS status=2→3 并写计数；任务定义每 10 分钟，但调度清单引用仍注释。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueReconcileServiceImpl.java:83#TargetIssueReconcileServiceImpl.reconcileOneBatch；newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:33#调度清单,last_verified:2026-12-08)。
- [newsoa.jpos-R027] `ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus`：JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录，并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器，不得把日志回写当成屏蔽生效。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ShieldApprovalAuditStatusUpdateImpl.java:50#ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/trace/impl/ShieldApprovalLogTraceImpl.java:54#ShieldApprovalLogTraceImpl.updateApprovalInstanceStatus,last_verified:2026-12-08)。
- [newsoa.jpos-R016] `JoySkyApprovalProcessListener.handleMsg`：原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl，并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原 FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 JoySkyUtil。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/JoySkyApprovalProcessListener.java:60#JoySkyApprovalProcessListener.handleMsg；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/utils/JoySkyUtil.java:53#JoySkyUtil.convertToActivityAuditStatus,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
