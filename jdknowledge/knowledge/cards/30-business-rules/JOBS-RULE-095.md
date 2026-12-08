---
schema_version: 1
id: JOBS-RULE-095
type: business-rule
title: 权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CA…
domain: jobs
tags:
- 权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人
- 并更新审批日志。
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人，并更新审批日志。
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
  legacy_id: newsoa.jpos-R018
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人，并更新审批日志。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CA…

## 定义
权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人，并更新审批日志。

## 结构
- [newsoa.jpos-R018] `PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus`：权限注销审批通过后：申请人仅注销/注销并转移及审批人注销均写 CANCELLED+当前到期时间；转移场景按申请日志中的活动清单批量修改 activity.erpId 给接收人，并更新审批日志。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/PermissionCancelApprovalInstanceUpdateImpl.java:134#PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
