---
schema_version: 1
id: JDK-OQ-007
type: open-question
title: C-007 comment_vs_implementation
domain: newsoa-jpos
tags:
- C-007
- newsoa.jpos
- open-question
- 代码同步
summary: TargetIssueAuditCallbackServiceImpl 在批次 CAS 成功后明确调用 activityDao.updateAuditStatus。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L13-L13
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-007
  repos:
  - newsoa.jpos
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-007
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-007 comment_vs_implementation

## 问题
comment_vs_implementation

## 现状
ETargetIssueAuditStatus 注释写“严禁改写接口活动主表 activity.audit_status”。

TargetIssueAuditCallbackServiceImpl 在批次 CAS 成功后明确调用 activityDao.updateAuditStatus。

## 待定
以实际代码记录“成功后还更新活动主表审批状态”，并保留该内部矛盾供后续确认。
