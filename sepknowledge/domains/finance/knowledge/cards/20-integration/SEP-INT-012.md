---
schema_version: 1
id: SEP-INT-012
type: integration
title: F-MAN-03 改为手工输入业务组/租户编码，去中文并转 num…
domain: finance
tags:
- F-MAN-03
- sep-man-fe
- integration
- 代码同步
- finance
summary: 改为手工输入业务组/租户编码，去中文并转 number；首次不查，详情返回恢复后查，重置只清空不查。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/man-fe/activity-list.md#L20-L20
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-MAN-03
  repo: sep-man-fe
  commit:
  - 9d1279b
  source_type: code
  upstream: sep-man-fe
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-MAN-03
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- sep-man-fe/src/pages/Activity/AvtivityList/index.tsx:34-50
- sep-man-fe/src/pages/Activity/AvtivityList/index.tsx:72-81
- sep-man-fe/src/pages/Activity/AvtivityList/index.tsx:258-295
gaps:
- 动作
---

# F-MAN-03 改为手工输入业务组/租户编码，去中文并转 num…

## 定义
改为手工输入业务组/租户编码，去中文并转 number；首次不查，详情返回恢复后查，重置只清空不查。

## 结构
改为手工输入业务组/租户编码，去中文并转 number；首次不查，详情返回恢复后查，重置只清空不查。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/man-fe/activity-list.md#L20-L20` |
