---
schema_version: 1
id: JDK-OQ-002
type: open-question
title: C-002 comment_value_mismatch
domain: fin-point-mall
tags:
- C-002
- fin-point-mall
- open-question
- 代码同步
summary: 实际默认值为整数 3600，SQL 按 MINUTE 使用，即 3600 分钟，不是 1 小时。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L8-L8
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-002
  repos:
  - fin-point-mall
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-002
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-002 comment_value_mismatch

## 问题
comment_value_mismatch

## 现状
getStuckDuration 注释写“默认 1h（3600 分钟）”。

实际默认值为整数 3600，SQL 按 MINUTE 使用，即 3600 分钟，不是 1 小时。

## 待定
候选事实写 3600 分钟；是否应改默认或注释不在只读任务中处理。
