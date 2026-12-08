---
schema_version: 1
id: JOBS-INT-058
type: integration
title: points-expire · events · 发送/后续触发
domain: jobs
tags:
- events
- 发送/后续触发
- jobs
- points-expire:events#发送/后续触发
summary: 发送/后续触发 - SmsController/NoticeController 支持短信和通知发送。
confidence: tentative
source_refs:
- applications/points-expire/system_facts/events.md#发送/后续触发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: points-expire:events#发送/后续触发
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/events.md
  legacy_line: 9
  legacy_end_line: 12
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: points-expire
  upstream: points-expire
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# points-expire · events · 发送/后续触发

## 定义
发送/后续触发 - SmsController/NoticeController 支持短信和通知发送。

## 结构
#### 发送/后续触发

- SmsController/NoticeController 支持短信和通知发送。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/events.md#发送/后续触发` |
