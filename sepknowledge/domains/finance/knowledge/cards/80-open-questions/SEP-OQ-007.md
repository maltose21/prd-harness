---
schema_version: 1
id: SEP-OQ-007
type: open-question
title: PM-07 补实际生效系统、接口和审批通过后的触发方。
domain: finance
tags:
- PM-07
- finance
- open-question
- 代码同步
summary: newadmin 负责表单附件和发起 JoySky，newsoa 负责审批状态和轨迹；增量未出现实际拦截用豆或退豆的执行链路。
confidence: tentative
source_refs:
- docs/knowledge-updates/2026-12-07/sepknowledge-applied.md#3. PM 冲突逐条对账（8/8，均未裁决）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: PM-07
  repos:
  - newadmin.jpos
  - newsoa.jpos
  commits:
  - fe1318f0
  - '13306121'
  blocking: true
  ask_to: PM
  legacy_id: PM-07
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:139-158
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:301-320
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ShieldApprovalAuditStatusUpdateImpl.java:50-107
gaps:
- 影响
---

# PM-07 补实际生效系统、接口和审批通过后的触发方。

## 问题
补实际生效系统、接口和审批通过后的触发方。

## 现状
newadmin 负责表单附件和发起 JoySky，newsoa 负责审批状态和轨迹；增量未出现实际拦截用豆或退豆的执行链路。

## 待定
不得把 newadmin/newsoa 写成拦截执行者。
