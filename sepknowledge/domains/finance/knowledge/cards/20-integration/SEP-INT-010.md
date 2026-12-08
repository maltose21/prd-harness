---
schema_version: 1
id: SEP-INT-010
type: integration
title: F-MAN-01 新增 /system/sagaTransacti…
domain: finance
tags:
- F-MAN-01
- sep-man-fe
- integration
- 代码同步
- finance
summary: 新增 /system/sagaTransaction 积压Saga事务查询；接 /exchangeOrder/recovery/transactions/page 和 /transaction?txId=...。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/man-fe/index.md#L31-L31
- domains/finance/knowledge/architecture/frontend-context/man-fe/saga-transaction.md#L8-L8
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-MAN-01
  repo: sep-man-fe
  commit:
  - 4ed9596
  - c34875b
  source_type: code
  upstream: sep-man-fe
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-MAN-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- sep-man-fe/src/router.tsx:415-423
- sep-man-fe/src/services/sagaTransaction.ts:64-75
gaps:
- 动作
---

# F-MAN-01 新增 /system/sagaTransacti…

## 定义
新增 /system/sagaTransaction 积压Saga事务查询；接 /exchangeOrder/recovery/transactions/page 和 /transaction?txId=...。

## 结构
新增 /system/sagaTransaction 积压Saga事务查询；接 /exchangeOrder/recovery/transactions/page 和 /transaction?txId=...。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/man-fe/index.md#L31-L31` |
