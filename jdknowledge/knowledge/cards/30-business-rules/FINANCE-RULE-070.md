---
schema_version: 1
id: FINANCE-RULE-070
type: business-rule
title: jingbean-binlake · business-rules…
domain: finance
tags:
- business-rules
- 业务规则要点
- finance
- jingbean-binlake:business-rules#业务规则要点
summary: 业务规则要点 - [jingbean-binlake-R001] AbstractBeanBalanceMessageListener.onMessage ：MQ 消费失败要抛异常触发重试，消息处理不能吞异常(last verified:2026-11-02)。
  - [jingbean-binlake-R002] A…
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jingbean-binlake/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-binlake
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jingbean-binlake-R001] AbstractBeanBalanceMessageListener.onMessage ：MQ 消费失败要抛异常触发重试，消息处理不能吞异常(last
    verified:2026-11-02)。 - [jingbean-binlake-R002] A…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-binlake · business-rules…

## 定义
业务规则要点 - [jingbean-binlake-R001] AbstractBeanBalanceMessageListener.onMessage ：MQ 消费失败要抛异常触发重试，消息处理不能吞异常(last verified:2026-11-02)。 - [jingbean-binlake-R002] A…

## 结构
#### 业务规则要点

- [jingbean-binlake-R001] `AbstractBeanBalanceMessageListener.onMessage`：MQ 消费失败要抛异常触发重试，消息处理不能吞异常(last_verified:2026-11-02)。
- [jingbean-binlake-R002] `AbstractBeanBalanceMessageListener.updateJingbeanCache`：普通京豆余额变更后更新缓存，余额展示依赖缓存一致性(last_verified:2026-11-02)。
- [jingbean-binlake-R003] `AbstractBeanBalanceMessageListener.updateMarketingbeanCache`：营销豆余额也有独立缓存更新，不能混用普通豆缓存(last_verified:2026-11-02)。
- [jingbean-binlake-R004] `JingbeanExpireBinlakeMqMessageListener.dealColumnData`：过期变更由专门监听处理，过期类需求需关注异步同步延迟(last_verified:2026-11-02)。
- [jingbean-binlake-R005] `JingbeanTradeRollbackMqMessageListener.rollbackNotRepeat`：交易回滚有重复判断，逆向消息需要幂等(last_verified:2026-11-02)。
- [jingbean-binlake-R006] `JingbeanTradeRollbackMqMessageListener.rollbackNotSuccess`：回滚结果要识别失败状态，失败消息不能当成功落展示(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点` |
