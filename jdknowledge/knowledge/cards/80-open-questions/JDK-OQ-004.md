---
schema_version: 1
id: JDK-OQ-004
type: open-question
title: C-004 comment_vs_implementation
domain: newadmin-jpos
tags:
- C-004
- newadmin.jpos
- open-question
- 代码同步
summary: resolveTargetIssueDisableReason 实际只拒绝非进行中及 auditStatus 为空/审批中；未显式排除驳回等其他状态。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L10-L10
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-004
  repos:
  - newadmin.jpos
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-004
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-004 comment_vs_implementation

## 问题
comment_vs_implementation

## 现状
ActivityHelper 注释称“只有审批通过+进行中”的定向发豆可用，并存在审批驳回专用文案常量。

resolveTargetIssueDisableReason 实际只拒绝非进行中及 auditStatus 为空/审批中；未显式排除驳回等其他状态。

## 待定
候选事实只写代码实际判断，不扩写为“所有非通过状态均拒绝”；驳回表现待产品/代码复核。
