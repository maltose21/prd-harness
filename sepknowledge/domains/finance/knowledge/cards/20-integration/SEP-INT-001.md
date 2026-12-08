---
schema_version: 1
id: SEP-INT-001
type: integration
title: F-SHOP-01 Fail 行新增二次确认重试，调用 /acti…
domain: finance
tags:
- F-SHOP-01
- fed.shop-brand
- integration
- 代码同步
- finance
summary: Fail 行新增二次确认重试，调用 /activity/ware/inventory/job/retry，传 jobId+businessType，按 retried/status 反馈并刷新。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/shop-brand/_menu-and-pages.md#L74-L74
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-SHOP-01
  repo: fed.shop-brand
  commit:
  - 85f6e2af
  source_type: code
  upstream: fed.shop-brand
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-SHOP-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fed.shop-brand/src/api/index.js:1020-1024
- fed.shop-brand/src/views/sepStockTask/index.vue:157-174
- fed.shop-brand/src/views/sepStockTask/index.vue:282-312
gaps:
- 动作
---

# F-SHOP-01 Fail 行新增二次确认重试，调用 /acti…

## 定义
Fail 行新增二次确认重试，调用 /activity/ware/inventory/job/retry，传 jobId+businessType，按 retried/status 反馈并刷新。

## 结构
Fail 行新增二次确认重试，调用 /activity/ware/inventory/job/retry，传 jobId+businessType，按 retried/status 反馈并刷新。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/shop-brand/_menu-and-pages.md#L74-L74` |
