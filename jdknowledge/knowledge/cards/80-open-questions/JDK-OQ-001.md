---
schema_version: 1
id: JDK-OQ-001
type: open-question
title: C-001 source_doc_vs_final_code
domain: fin-point-mall
tags:
- C-001
- fin-point-mall
- open-question
- 代码同步
summary: 最终代码 supports 仅 JD_PAY_COUPON(28)，恢复按 txId 查执行计划与动作记录定位节点。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L7-L7
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-001
  repos:
  - fin-point-mall
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-001
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-001 source_doc_vs_final_code

## 问题
source_doc_vs_final_code

## 现状
新增系分文档仍写恢复同时支持 JD_PAY_COUPON(28) 与 PAY_COUPON(14)，并描述早期按兑换单/固定节点恢复。

最终代码 supports 仅 JD_PAY_COUPON(28)，恢复按 txId 查执行计划与动作记录定位节点。

## 待定
事实候选以最终代码为准；文档只作历史设计，不写 PAY_COUPON 已支持。
