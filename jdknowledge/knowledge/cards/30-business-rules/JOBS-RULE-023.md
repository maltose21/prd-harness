---
schema_version: 1
id: JOBS-RULE-023
type: business-rule
title: jingbean-data-work · business-rul…
domain: jobs
tags:
- business-rules
- 业务规则要点
- jobs
- jingbean-data-work:business-rules#业务规则要点
summary: 业务规则要点 - [jingbean-data-work-R001] IncomeExpendMqListener.checkFilterIncomeExpendMq ：收支消息先过过滤校验，未通过会被丢弃(last verified:2026-11-02)。
  - [jingbean-data-work-R002]…
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-data-work
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jingbean-data-work-R001] IncomeExpendMqListener.checkFilterIncomeExpendMq ：收支消息先过过滤校验，未通过会被丢弃(last
    verified:2026-11-02)。 - [jingbean-data-work-R002]…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · business-rul…

## 定义
业务规则要点 - [jingbean-data-work-R001] IncomeExpendMqListener.checkFilterIncomeExpendMq ：收支消息先过过滤校验，未通过会被丢弃(last verified:2026-11-02)。 - [jingbean-data-work-R002]…

## 结构
#### 业务规则要点

- [jingbean-data-work-R001] `IncomeExpendMqListener.checkFilterIncomeExpendMq`：收支消息先过过滤校验，未通过会被丢弃(last_verified:2026-11-02)。
- [jingbean-data-work-R002] `IncomeExpendMqListener.handleMessageCommon`：按消息流水统计用户收支，统计口径依赖流水消息(last_verified:2026-11-02)。
- [jingbean-data-work-R003] `IncomeExpendMqListener.buildJingbeanSysmessEntity`：消费消息会构造系统消息实体，字段缺失会影响统计(last_verified:2026-11-02)。
- [jingbean-data-work-R004] `UserMontStatDrcMqMessageListener.onMessage`：用户月统计通过 DRC/MQ 消息触发(last_verified:2026-11-02)。
- [jingbean-data-work-R005] `ReRunIncomeExpendMonthServiceImpl.handle`：月度收支支持回跑处理(last_verified:2026-11-02)。
- [jingbean-data-work-R006] `UserStatisticsRpcImpl.saveOrUpdateUserStatistics`：用户统计可通过 RPC 保存或更新，重复上报应更新而非新增(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/business-rules.md#业务规则要点` |
