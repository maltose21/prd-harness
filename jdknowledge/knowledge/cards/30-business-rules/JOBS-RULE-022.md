---
schema_version: 1
id: JOBS-RULE-022
type: business-rule
title: jbeanAccount · data-model · TRD-批…
domain: jobs
tags:
- data-model
- TRD-批次5-jbeanAccount
- jobs
- jbeanAccount:data-model#TRD-批次5-jbeanAccount
summary: '[TRD-批次5-jbeanAccount] - TRD-其他-KSA交易流水 TransactionDetailTransform 包含transactionCode、pin、businessId、amount、marketingAmount、callerId、site、pointsType、accountNo、t…'
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/data-model.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount:data-model#TRD-批次5-jbeanAccount
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: section
  trigger: TRD-批次5-jbeanAccount
  conclusion: '[TRD-批次5-jbeanAccount] - TRD-其他-KSA交易流水 TransactionDetailTransform 包含transactionCode、pin、businessId、amount、marketingAmount、callerId、site、pointsType、accountNo、t…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · data-model · TRD-批…

## 定义
[TRD-批次5-jbeanAccount] - TRD-其他-KSA交易流水 TransactionDetailTransform 包含transactionCode、pin、businessId、amount、marketingAmount、callerId、site、pointsType、accountNo、t…

## 结构
#### [TRD-批次5-jbeanAccount]

- TRD-其他-KSA交易流水`TransactionDetailTransform`包含transactionCode、pin、businessId、amount、marketingAmount、callerId、site、pointsType、accountNo、tenantId。
- TRD-其他-KSA过期消息`points_expire`包含pin、bu、pointType、tenantId、amount、expireTime、accountNumber，字段均为不可空。
- TRD-2025-Q2-13统计模型需新增/复用domain字段并落库，同时推送到大数据表供费用效率分析。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/data-model.md#TRD-批次5-jbeanAccount` |
