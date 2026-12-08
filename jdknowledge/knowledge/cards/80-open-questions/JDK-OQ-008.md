---
schema_version: 1
id: JDK-OQ-008
type: open-question
title: C-008 operation_semantics_gap
domain: newadmin-jpos
tags:
- C-008
- newadmin.jpos
- open-question
- 代码同步
summary: newsoa JOB-1 生成任务时 context.targetType 固定 TargetType.AWARD，未见按 operateType 分支。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L14-L14
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-008
  repos:
  - newadmin.jpos
  - newsoa.jpos
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-008
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-008 operation_semantics_gap

## 问题
operation_semantics_gap

## 现状
admin 申请入参 operateType 允许 1=扣除/0=发放并用于审批展示。

newsoa JOB-1 生成任务时 context.targetType 固定 TargetType.AWARD，未见按 operateType 分支。

## 待定
不得将本增量描述为扣除执行也已落地；扣除是否仅展示/是否后续实现列待核。
