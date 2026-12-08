---
schema_version: 1
id: SEP-INT-015
type: integration
title: F-MAN-06 默认请输入，新增去中文 normalize 和 …
domain: finance
tags:
- F-MAN-06
- sep-man-fe
- integration
- 代码同步
- finance
summary: 默认请输入，新增去中文 normalize 和 onBlur；活动/商品编码输入直接使用。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/man-fe/index.md#L66-L66
- domains/finance/knowledge/architecture/frontend-context/man-fe/activity-list.md#L21-L21
- domains/finance/knowledge/architecture/frontend-context/man-fe/product-list.md#L23-L23
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-MAN-06
  repo: sep-man-fe
  commit:
  - 9d1279b
  source_type: code
  upstream: sep-man-fe
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-MAN-06
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- sep-man-fe/src/components/FormElement/NormalInput.tsx:7-28
gaps:
- 动作
---

# F-MAN-06 默认请输入，新增去中文 normalize 和 …

## 定义
默认请输入，新增去中文 normalize 和 onBlur；活动/商品编码输入直接使用。

## 结构
默认请输入，新增去中文 normalize 和 onBlur；活动/商品编码输入直接使用。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/man-fe/index.md#L66-L66` |
