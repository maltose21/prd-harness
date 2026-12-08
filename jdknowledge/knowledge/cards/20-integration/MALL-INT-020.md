---
schema_version: 1
id: MALL-INT-020
type: integration
title: point-shop-sep-score · events · 接…
domain: mall
tags:
- events
- 接收/触发
- mall
- point-shop-sep-score:events#接收/触发
summary: 接收/触发 - SepScoreService/SepScoreOutService 接收积分操作调用。
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/events.md#接收/触发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:events#接收/触发
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/events.md
  legacy_line: 5
  legacy_end_line: 8
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep-score
  upstream: point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep-score · events · 接…

## 定义
接收/触发 - SepScoreService/SepScoreOutService 接收积分操作调用。

## 结构
#### 接收/触发

- SepScoreService/SepScoreOutService 接收积分操作调用。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/events.md#接收/触发` |
