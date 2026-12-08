---
schema_version: 1
id: JDK-OQ-010
type: open-question
title: C-010 recovery_failure_open_gap
domain: newsoa-jpos
tags:
- C-010
- newsoa.jpos
- open-question
- 代码同步
summary: generateTasksForBatch 在查不到活动规则时直接记录错误并 return；该返回发生在 CAS 置执行中之后，未终止或回滚批次，不能声称该异常会自动完整恢复。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L16-L16
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-010
  repos:
  - newsoa.jpos
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-010
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-010 recovery_failure_open_gap

## 问题
recovery_failure_open_gap

## 现状
一般任务生成流程描述为 CAS 后生成并等待收口。

generateTasksForBatch 在查不到活动规则时直接记录错误并 return；该返回发生在 CAS 置执行中之后，未终止或回滚批次，不能声称该异常会自动完整恢复。

## 待定
登记为待补证据/风险，不生成“异常自动终止”的事实。
