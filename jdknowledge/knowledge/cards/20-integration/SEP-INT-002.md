---
schema_version: 1
id: SEP-INT-002
type: integration
title: dispatchsvc · capabilities · C1.…
domain: sep
tags:
- capabilities
- C1. 积分/京豆迁移调度与消息消费
- sep
- dispatchsvc:capabilities#C1. 积分/京豆迁移调度与消息消费
summary: C1. 积分/京豆迁移调度与消息消费 - 业务说明：消费多业务线迁移 MQ，处理收入/消费豆迁移、活动状态任务和冻结字段修复。 - upstream： - 迁移 MQ/定时任务 - downstream： - 营销豆/京豆流水表
  - 活动规则任务 - 动态 SQL/数据比对
confidence: tentative
source_refs:
- applications/dispatchsvc/system_facts/capabilities.md#C1. 积分/京豆迁移调度与消息消费
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: dispatchsvc:capabilities#C1. 积分/京豆迁移调度与消息消费
  legacy_type: section
  legacy_path: applications/dispatchsvc/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: dispatchsvc
  upstream: dispatchsvc
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# dispatchsvc · capabilities · C1.…

## 定义
C1. 积分/京豆迁移调度与消息消费 - 业务说明：消费多业务线迁移 MQ，处理收入/消费豆迁移、活动状态任务和冻结字段修复。 - upstream： - 迁移 MQ/定时任务 - downstream： - 营销豆/京豆流水表 - 活动规则任务 - 动态 SQL/数据比对

## 结构
##### C1. 积分/京豆迁移调度与消息消费

- 业务说明：消费多业务线迁移 MQ，处理收入/消费豆迁移、活动状态任务和冻结字段修复。
- upstream：
- 迁移 MQ/定时任务
- downstream：
- 营销豆/京豆流水表
- 活动规则任务
- 动态 SQL/数据比对

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/dispatchsvc/system_facts/capabilities.md#C1. 积分/京豆迁移调度与消息消费` |
