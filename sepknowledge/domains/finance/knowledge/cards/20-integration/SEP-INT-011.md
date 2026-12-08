---
schema_version: 1
id: SEP-INT-011
type: integration
title: F-MAN-02 支持兑换单/类型/积压时长筛选，展示事务/兑换单…
domain: finance
tags:
- F-MAN-02
- sep-man-fe
- integration
- 代码同步
- finance
summary: 支持兑换单/类型/积压时长筛选，展示事务/兑换单/状态/模式/分片/时间/重试；游标仅下一页，单条处理二次确认后刷新。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/man-fe/saga-transaction.md#L13-L13
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-MAN-02
  repo: sep-man-fe
  commit:
  - c34875b
  - 59a1f6a
  source_type: code
  upstream: sep-man-fe
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-MAN-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- sep-man-fe/src/pages/System/sagaTransaction/index.tsx:78-150
- sep-man-fe/src/pages/System/sagaTransaction/index.tsx:157-235
- sep-man-fe/src/pages/System/sagaTransaction/index.tsx:250-296
gaps:
- 动作
---

# F-MAN-02 支持兑换单/类型/积压时长筛选，展示事务/兑换单…

## 定义
支持兑换单/类型/积压时长筛选，展示事务/兑换单/状态/模式/分片/时间/重试；游标仅下一页，单条处理二次确认后刷新。

## 结构
支持兑换单/类型/积压时长筛选，展示事务/兑换单/状态/模式/分片/时间/重试；游标仅下一页，单条处理二次确认后刷新。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/man-fe/saga-transaction.md#L13-L13` |
