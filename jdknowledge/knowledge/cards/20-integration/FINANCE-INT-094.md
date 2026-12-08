---
schema_version: 1
id: FINANCE-INT-094
type: integration
title: pop-bean-man · events · 发送/后续触发
domain: finance
tags:
- events
- 发送/后续触发
- finance
- pop-bean-man:events#发送/后续触发
summary: 发送/后续触发 - SendMessageUtil/BeanSendMqDO 表示后台会触发或补偿发豆消息。
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/events.md#发送/后续触发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean-man:events#发送/后续触发
  legacy_type: section
  legacy_path: applications/pop-bean-man/system_facts/events.md
  legacy_line: 9
  legacy_end_line: 12
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean-man
  upstream: pop-bean-man
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# pop-bean-man · events · 发送/后续触发

## 定义
发送/后续触发 - SendMessageUtil/BeanSendMqDO 表示后台会触发或补偿发豆消息。

## 结构
#### 发送/后续触发

- SendMessageUtil/BeanSendMqDO 表示后台会触发或补偿发豆消息。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/events.md#发送/后续触发` |
