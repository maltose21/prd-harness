---
schema_version: 1
id: FINANCE-INT-081
type: integration
title: newadmin.jpos · events · 发送/后续触发
domain: finance
tags:
- events
- 发送/后续触发
- finance
- newadmin.jpos:events#发送/后续触发
summary: 发送/后续触发 - ActivityServiceImpl.updateActivityApplicantAsync 会异步更新财务申请人信息。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/events.md#发送/后续触发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:events#发送/后续触发
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/events.md
  legacy_line: 9
  legacy_end_line: 12
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newadmin.jpos
  upstream: newadmin.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · events · 发送/后续触发

## 定义
发送/后续触发 - ActivityServiceImpl.updateActivityApplicantAsync 会异步更新财务申请人信息。

## 结构
#### 发送/后续触发

- ActivityServiceImpl.updateActivityApplicantAsync 会异步更新财务申请人信息。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/events.md#发送/后续触发` |
