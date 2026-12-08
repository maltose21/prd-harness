---
schema_version: 1
id: JOBS-RULE-098
type: business-rule
title: 定向发豆审批回调按独立 processKey 精确分流，FINIS…
domain: jobs
tags:
- 定向发豆审批回调按独立 processKey 精确分流
- FINISH→通过+待执行
- ROLLBACK/END→驳回+终止
- 定时任务
- job
- 补偿
- 回刷
- 重刷
summary: 定向发豆审批回调按独立 processKey 精确分流，FINISH→通过+待执行，ROLLBACK/END→驳回+终止，CANCEL→取消+终止；主库按 processInstanceId 查批次，audit status=0+status=0
  CAS 防重，驳回原因最多 512 字符；成功后还更新活动主表审批状态。
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R021
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 27
  legacy_end_line: 27
  last_verified_basis: legacy_last_verified
  code_anchor: TargetIssueAuditCallbackServiceImpl.handleAuditCallback
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 定向发豆审批回调按独立 processKey 精确分流，FINISH→通过+待执行，ROLLBACK/END→驳回+终止，CANCEL→取消+终止；主库按 processInstanceId 查批次，audit status=0+status=0
    CAS 防重，驳回原因最多 512 字符；成功后还更新活动主表审批状态。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定向发豆审批回调按独立 processKey 精确分流，FINIS…

## 定义
定向发豆审批回调按独立 processKey 精确分流，FINISH→通过+待执行，ROLLBACK/END→驳回+终止，CANCEL→取消+终止；主库按 processInstanceId 查批次，audit status=0+status=0 CAS 防重，驳回原因最多 512 字符；成功后还更新活动主表审批状态。

## 结构
- [newsoa.jpos-R021] `TargetIssueAuditCallbackServiceImpl.handleAuditCallback`：定向发豆审批回调按独立 processKey 精确分流，FINISH→通过+待执行，ROLLBACK/END→驳回+终止，CANCEL→取消+终止；主库按 processInstanceId 查批次，audit_status=0+status=0 CAS 防重，驳回原因最多 512 字符；成功后还更新活动主表审批状态。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:56#TargetIssueAuditCallbackServiceImpl.handleAuditCallback；newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyMapper.xml:76#TargetIssueApply.updateAuditResult,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
