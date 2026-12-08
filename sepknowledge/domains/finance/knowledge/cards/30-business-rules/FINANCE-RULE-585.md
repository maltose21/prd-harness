---
schema_version: 1
id: FINANCE-RULE-585
type: business-rule
title: system-overview · 数据同步
domain: finance
tags:
- system-overview
- 数据同步
- finance
- finance:system-overview.md#数据同步
summary: 数据同步
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#数据同步
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#数据同步
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 166
  legacy_end_line: 172
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 数据同步
  conclusion: 数据同步
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 数据同步

## 定义
数据同步

## 结构
##### 数据同步

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| jd-sep（老架构）[arch:jd-sep] | 商品/活动/库存数据源（master）、SOA 对外服务 | 共享 DB 直读 + binlog MQ + JSF |
| Elasticsearch | 兑换单/商品搜索 | 各自索引，binlog MQ 同步 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#数据同步` |
