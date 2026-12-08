---
schema_version: 1
id: JDK-OQ-006
type: open-question
title: C-006 stale_interface_comment
domain: newsoa-jpos
tags:
- C-006
- newsoa.jpos
- open-question
- 代码同步
summary: 最终 ETargetIssueApplyStatus.EXECUTABLE_VALUES 仅包含 WAIT_EXECUTE=1，SQL 按该集合扫描。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L12-L12
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-006
  repos:
  - newsoa.jpos
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-006
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-006 stale_interface_comment

## 问题
stale_interface_comment

## 现状
TargetIssueTaskGenerateService 接口注释仍写扫描 status IN (1,5) 且 status=5 不改状态。

最终 ETargetIssueApplyStatus.EXECUTABLE_VALUES 仅包含 WAIT_EXECUTE=1，SQL 按该集合扫描。

## 待定
候选事实仅写 status=1，不保留 5 的历史口径。
