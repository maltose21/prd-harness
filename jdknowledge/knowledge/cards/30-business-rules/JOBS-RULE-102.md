---
schema_version: 1
id: JOBS-RULE-102
type: business-rule
title: JoySky 屏蔽流程消费仅按 beanUseShield/bea…
domain: jobs
tags:
- JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录
- 并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器
- 不得把日志回写当成屏蔽生效。
- 定时任务
- job
- 补偿
- 回刷
- 重刷
summary: JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录，并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器，不得把日志回写当成屏蔽生效。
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
  legacy_id: newsoa.jpos-R027
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录，并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器，不得把日志回写当成屏蔽生效。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# JoySky 屏蔽流程消费仅按 beanUseShield/bea…

## 定义
JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录，并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器，不得把日志回写当成屏蔽生效。

## 结构
- [newsoa.jpos-R027] `ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus`：JoySky 屏蔽流程消费仅按 beanUseShield/beanReturnShield processKey 回写申请与审批日志；轨迹 MQ 另按审批人插入/更新记录，并跳过 joysky 系统用户。该增量未包含实际用豆/返豆屏蔽执行器，不得把日志回写当成屏蔽生效。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ShieldApprovalAuditStatusUpdateImpl.java:50#ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/trace/impl/ShieldApprovalLogTraceImpl.java:54#ShieldApprovalLogTraceImpl.updateApprovalInstanceStatus,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
