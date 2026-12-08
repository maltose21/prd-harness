---
schema_version: 1
id: JOBS-RULE-096
type: business-rule
title: 用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→V…
domain: jobs
tags:
- 用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID
- 未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0 点 cron
- 调度清单引用仍注释
- 定时任务
- job
- 补偿
- 回刷
- 重刷
summary: 用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID，未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0 点 cron，调度清单引用仍注释，不能认定自动任务已启用。
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R019
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: UserStatusConverter.fromErpStatus
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID，未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0
    点 cron，调度清单引用仍注释，不能认定自动任务已启用。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→V…

## 定义
用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID，未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0 点 cron，调度清单引用仍注释，不能认定自动任务已启用。

## 结构
- [newsoa.jpos-R019] `UserStatusConverter.fromErpStatus`：用户状态同步组合申请人与审批人两阶段：主数据 1/2 且未过期→VALID、已过期→CANCELLED、0/不存在或离职→INVALID，未知状态默认 VALID；审批人失效会按部门移除申请人关系。虽然定义每日 0 点 cron，调度清单引用仍注释，不能认定自动任务已启用。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/convert/UserStatusConverter.java:26#UserStatusConverter.fromErpStatus；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/impl/UserStatusTaskServiceImpl.java:22#UserStatusTaskServiceImpl.syncUserStatus；newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:97#调度清单,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
