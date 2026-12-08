---
schema_version: 1
id: SEP-INT-004
type: integration
title: F-C-02 读取 OrderDetail 并传提单组件，与 Se…
domain: finance
tags:
- F-C-02
- jdreact-jsbundle-JDReactSEP
- integration
- 代码同步
- finance
summary: 读取 OrderDetail 并传提单组件，与 Settlement 切量并列。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md#L87-L87
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-C-02
  repo: jdreact-jsbundle-JDReactSEP
  commit:
  - 77b2ea6
  source_type: code
  upstream: jdreact-jsbundle-JDReactSEP
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-C-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/ProductDetail/index.js:119-130
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/ProductDetail/index.js:1164-1169
gaps:
- 动作
---

# F-C-02 读取 OrderDetail 并传提单组件，与 Se…

## 定义
读取 OrderDetail 并传提单组件，与 Settlement 切量并列。

## 结构
读取 OrderDetail 并传提单组件，与 Settlement 切量并列。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md#L87-L87` |
