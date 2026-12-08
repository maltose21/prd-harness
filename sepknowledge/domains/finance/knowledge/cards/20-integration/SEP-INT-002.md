---
schema_version: 1
id: SEP-INT-002
type: integration
title: F-SHOP-02 新增 Processing/Success/F…
domain: finance
tags:
- F-SHOP-02
- fed.shop-brand
- integration
- 代码同步
- finance
summary: 新增 Processing/Success/Fail 筛选；点击失败状态弹 remark，空值显示 -。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/shop-brand/_menu-and-pages.md#L75-L75
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-SHOP-02
  repo: fed.shop-brand
  commit:
  - 85f6e2af
  source_type: code
  upstream: fed.shop-brand
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-SHOP-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fed.shop-brand/src/views/sepStockTask/index.vue:30-44
- fed.shop-brand/src/views/sepStockTask/index.vue:134-145
- fed.shop-brand/src/views/sepStockTask/index.vue:245-280
gaps:
- 动作
---

# F-SHOP-02 新增 Processing/Success/F…

## 定义
新增 Processing/Success/Fail 筛选；点击失败状态弹 remark，空值显示 -。

## 结构
新增 Processing/Success/Fail 筛选；点击失败状态弹 remark，空值显示 -。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/shop-brand/_menu-and-pages.md#L75-L75` |
