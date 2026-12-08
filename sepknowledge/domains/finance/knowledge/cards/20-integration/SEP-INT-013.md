---
schema_version: 1
id: SEP-INT-013
type: integration
title: F-MAN-04 业务组/租户改编码输入；租户失焦才加载商品分组；…
domain: finance
tags:
- F-MAN-04
- sep-man-fe
- integration
- 代码同步
- finance
summary: 业务组/租户改编码输入；租户失焦才加载商品分组；首次不查、详情返回恢复、重置清空不查。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/man-fe/product-list.md#L22-L22
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-MAN-04
  repo: sep-man-fe
  commit:
  - 9d1279b
  source_type: code
  upstream: sep-man-fe
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-MAN-04
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- sep-man-fe/src/pages/ProductManage/ProductList/index.tsx:31-51
- sep-man-fe/src/pages/ProductManage/ProductList/index.tsx:66-74
- sep-man-fe/src/pages/ProductManage/ProductList/index.tsx:227-249
- sep-man-fe/src/pages/ProductManage/ProductList/index.tsx:258-278
gaps:
- 动作
---

# F-MAN-04 业务组/租户改编码输入；租户失焦才加载商品分组；…

## 定义
业务组/租户改编码输入；租户失焦才加载商品分组；首次不查、详情返回恢复、重置清空不查。

## 结构
业务组/租户改编码输入；租户失焦才加载商品分组；首次不查、详情返回恢复、重置清空不查。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/man-fe/product-list.md#L22-L22` |
