---
schema_version: 1
id: FINANCE-RULE-080
type: business-rule
title: 营销豆余额binlake消息按pin、id、end time解析后…
domain: finance
tags:
- 营销豆余额binlake消息按pin、id、end_time解析后写过期任务并更新上限缓存
- 过期通知不能绕过该异步入口
- finance
- MarketingbeanBalanceBinlakeMqMessageListener.handleMessage
- jingbean-binlake-R008
summary: 营销豆余额binlake消息按pin、id、end time解析后写过期任务并更新上限缓存，过期通知不能绕过该异步入口
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/business-rules.md#TRD-批次5-jingbean-binlake
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake-R008
  legacy_type: rule
  legacy_path: applications/jingbean-binlake/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: MarketingbeanBalanceBinlakeMqMessageListener.handleMessage
  source: TRD-批次5
  repo: jingbean-binlake
  rule_type: rule
  trigger: TRD-批次5-jingbean-binlake
  conclusion: 营销豆余额binlake消息按pin、id、end time解析后写过期任务并更新上限缓存，过期通知不能绕过该异步入口
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 营销豆余额binlake消息按pin、id、end time解析后…

## 定义
营销豆余额binlake消息按pin、id、end time解析后写过期任务并更新上限缓存，过期通知不能绕过该异步入口

## 结构
- [jingbean-binlake-R008] `MarketingbeanBalanceBinlakeMqMessageListener.handleMessage`:营销豆余额binlake消息按pin、id、end_time解析后写过期任务并更新上限缓存，过期通知不能绕过该异步入口(来源:TRD-2025-Q2-7-plus过期通知,代码已验证MarketingbeanBalanceBinlakeMqMessageListener.handleMessage,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/business-rules.md#TRD-批次5-jingbean-binlake` |
