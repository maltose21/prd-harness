---
schema_version: 1
id: FINANCE-RULE-071
type: business-rule
title: MQ 消费失败要抛异常触发重试，消息处理不能吞异常
domain: finance
tags:
- MQ 消费失败要抛异常触发重试
- 消息处理不能吞异常
- finance
- AbstractBeanBalanceMessageListener.onMessage
- jingbean-binlake-R001
summary: MQ 消费失败要抛异常触发重试，消息处理不能吞异常
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake-R001
  legacy_type: rule
  legacy_path: applications/jingbean-binlake/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: AbstractBeanBalanceMessageListener.onMessage
  source: code
  repo: jingbean-binlake
  rule_type: rule
  trigger: 业务规则要点
  conclusion: MQ 消费失败要抛异常触发重试，消息处理不能吞异常
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# MQ 消费失败要抛异常触发重试，消息处理不能吞异常

## 定义
MQ 消费失败要抛异常触发重试，消息处理不能吞异常

## 结构
- [jingbean-binlake-R001] `AbstractBeanBalanceMessageListener.onMessage`：MQ 消费失败要抛异常触发重试，消息处理不能吞异常(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点` |
