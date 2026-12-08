---
schema_version: 1
id: SEP-INT-014
type: integration
title: F-MAN-05 仅保留 code、名称、积分通道、账户类型4项；…
domain: finance
tags:
- F-MAN-05
- sep-man-fe
- integration
- 代码同步
- finance
summary: 仅保留 code、名称、积分通道、账户类型4项；两组兑换类型勾选保留。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/man-fe/business-list.md#L24-L24
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-MAN-05
  repo: sep-man-fe
  commit:
  - 9d1279b
  source_type: code
  upstream: sep-man-fe
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-MAN-05
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- sep-man-fe/src/pages/BusinessManage/BusinessList/index.tsx:247-284
gaps:
- 动作
---

# F-MAN-05 仅保留 code、名称、积分通道、账户类型4项；…

## 定义
仅保留 code、名称、积分通道、账户类型4项；两组兑换类型勾选保留。

## 结构
仅保留 code、名称、积分通道、账户类型4项；两组兑换类型勾选保留。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/man-fe/business-list.md#L24-L24` |
