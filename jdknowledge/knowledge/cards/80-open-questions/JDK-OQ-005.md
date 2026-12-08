---
schema_version: 1
id: JDK-OQ-005
type: open-question
title: C-005 cross_repo_transaction_code…
domain: marketingbeans
tags:
- C-005
- marketingbeans
- open-question
- 代码同步
summary: marketingbeans 改为 93 字符；newadmin 上传预检仍为 100 字符且模拟 target_award_/deduct_；newsoa 新批次实际 SN=activityId_applyNo_pin[_bill1][_bill2]。三者不是同一可合并阈值/格式。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L11-L11
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-005
  repos:
  - marketingbeans
  - newadmin.jpos
  - newsoa.jpos
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-005
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-005 cross_repo_transaction_code…

## 问题
cross_repo_transaction_code_contract

## 现状
旧口径容易把 transactionCode 统一理解为 100 字节或 target_award_ 前缀规则。

marketingbeans 改为 93 字符；newadmin 上传预检仍为 100 字符且模拟 target_award_/deduct_；newsoa 新批次实际 SN=activityId_applyNo_pin[_bill1][_bill2]。三者不是同一可合并阈值/格式。

## 待定
各仓分别记事实，不自行统一；跨仓完整资金 SN 契约与预检是否覆盖派生后缀列为待核。
