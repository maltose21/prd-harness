---
schema_version: 1
id: FINANCE-INT-063
type: integration
title: marketingbeans · events · 接收/触发
domain: finance
tags:
- events
- 接收/触发
- finance
- marketingbeans:events#接收/触发
summary: 接收/触发 - MarketingConsumeRollbackService/SingleMarketingConsumeRollbackService 表示回滚消费任务入口。
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/events.md#接收/触发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:events#接收/触发
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/events.md
  legacy_line: 5
  legacy_end_line: 8
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · events · 接收/触发

## 定义
接收/触发 - MarketingConsumeRollbackService/SingleMarketingConsumeRollbackService 表示回滚消费任务入口。

## 结构
#### 接收/触发

- MarketingConsumeRollbackService/SingleMarketingConsumeRollbackService 表示回滚消费任务入口。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/events.md#接收/触发` |
