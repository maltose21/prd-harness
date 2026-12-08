---
schema_version: 1
id: JDK-OQ-003
type: open-question
title: C-003 pagination_consistency_risk
domain: fin-point-mall
tags:
- C-003
- fin-point-mall
- open-question
- 代码同步
summary: 游标对象 lastId 实际填 bizId，SQL 同时间条件也比较 biz_id 而非 id；因此不能声称游标与排序字段完全一致。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L9-L9
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-003
  repos:
  - fin-point-mall
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-003
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-003 pagination_consistency_risk

## 问题
pagination_consistency_risk

## 现状
跨库归并按 gmtCreate+id 排序，SQL ORDER BY 同样是 gmt_create,id。

游标对象 lastId 实际填 bizId，SQL 同时间条件也比较 biz_id 而非 id；因此不能声称游标与排序字段完全一致。

## 待定
只登记现状，不将“无重无漏”写成事实；建议后续代码评审补证/修复。
