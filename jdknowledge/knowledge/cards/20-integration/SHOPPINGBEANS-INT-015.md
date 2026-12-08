---
schema_version: 1
id: SHOPPINGBEANS-INT-015
type: integration
title: admin.shoppingbeans.jd.local · ev…（2）
domain: shoppingbeans
tags:
- events
- 发送/后续触发
- shoppingbeans
- admin.shoppingbeans.jd.local:events#发送/后续触发
summary: 发送/后续触发 - 写入 ACF 台账并调用京豆/积分发放链路。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/events.md#发送/后续触发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:events#发送/后续触发
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/events.md
  legacy_line: 9
  legacy_end_line: 12
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · ev…（2）

## 定义
发送/后续触发 - 写入 ACF 台账并调用京豆/积分发放链路。

## 结构
#### 发送/后续触发

- 写入 ACF 台账并调用京豆/积分发放链路。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/events.md#发送/后续触发` |
