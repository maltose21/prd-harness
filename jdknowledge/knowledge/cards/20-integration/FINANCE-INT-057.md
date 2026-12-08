---
schema_version: 1
id: FINANCE-INT-057
type: integration
title: marketingbeans · capabilities · C…
domain: finance
tags:
- capabilities
- C1. 营销豆逆向回滚任务
- finance
- marketingbeans:capabilities#C1. 营销豆逆向回滚任务
summary: C1. 营销豆逆向回滚任务 - 业务说明：对营销豆消费后的退款/退货进行异步回滚、余额更新、过期处理和缓存清理。 - upstream： - jifen-soa 逆向/扣减链路 - 营销活动退款任务 - downstream：
  - jingbean-core 余额/流水能力 - JMQ 任务 - Redis 缓存 -…
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/capabilities.md#C1. 营销豆逆向回滚任务
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:capabilities#C1. 营销豆逆向回滚任务
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 18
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

# marketingbeans · capabilities · C…

## 定义
C1. 营销豆逆向回滚任务 - 业务说明：对营销豆消费后的退款/退货进行异步回滚、余额更新、过期处理和缓存清理。 - upstream： - jifen-soa 逆向/扣减链路 - 营销活动退款任务 - downstream： - jingbean-core 余额/流水能力 - JMQ 任务 - Redis 缓存 -…

## 结构
##### C1. 营销豆逆向回滚任务

- 业务说明：对营销豆消费后的退款/退货进行异步回滚、余额更新、过期处理和缓存清理。
- upstream：
- jifen-soa 逆向/扣减链路
- 营销活动退款任务
- downstream：
- jingbean-core 余额/流水能力
- JMQ 任务
- Redis 缓存
- MySQL 分表

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/capabilities.md#C1. 营销豆逆向回滚任务` |
