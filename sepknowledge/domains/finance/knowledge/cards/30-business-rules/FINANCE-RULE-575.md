---
schema_version: 1
id: FINANCE-RULE-575
type: business-rule
title: system-overview · 模块地图
domain: finance
tags:
- system-overview
- 模块地图
- finance
- finance:system-overview.md#模块地图
summary: 模块地图
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#模块地图
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#模块地图
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 37
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模块地图
  conclusion: 模块地图
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 模块地图

## 定义
模块地图

## 结构
#### 模块地图

> 积分商城 sep 核心 4 仓：jd-sep、fin-point-mall、point-shop/sep、point-shop/sep-score；其京豆余额能力另依赖京豆生态底座（见末节）。完整 23 仓登记见 `architecture/subsystem-registry.md`。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#模块地图` |
