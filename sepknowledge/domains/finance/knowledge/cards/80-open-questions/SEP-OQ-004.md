---
schema_version: 1
id: SEP-OQ-004
type: open-question
title: PM-04 确认活动主表审批状态同步是否为正式要求。
domain: finance
tags:
- PM-04
- finance
- open-question
- 代码同步
summary: newadmin 枚举注释严禁改 activity.audit_status；newsoa 批次 CAS 成功后仍调用 activityDao.updateAuditStatus。
confidence: tentative
source_refs:
- docs/knowledge-updates/2026-12-07/sepknowledge-applied.md#3. PM 冲突逐条对账（8/8，均未裁决）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: PM-04
  repos:
  - newadmin.jpos
  - newsoa.jpos
  commits:
  - d9bf92998
  - 84c89949
  blocking: true
  ask_to: PM
  legacy_id: PM-04
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueAuditStatus.java:4-8
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:95-109
gaps:
- 影响
---

# PM-04 确认活动主表审批状态同步是否为正式要求。

## 问题
确认活动主表审批状态同步是否为正式要求。

## 现状
newadmin 枚举注释严禁改 activity.audit_status；newsoa 批次 CAS 成功后仍调用 activityDao.updateAuditStatus。

## 待定
未裁决前两端矛盾原样保留。
