---
schema_version: 1
id: JDK-OQ-009
type: open-question
title: C-009 scheduler_not_wired
domain: newsoa-jpos
tags:
- C-009
- newsoa.jpos
- open-question
- 代码同步
summary: spring-config-configuration-job.xml 中三个 ref 均为注释，不能仅凭 bean/cron 断言生产自动启用。
confidence: tentative
source_refs:
- product-prd-framework/_meta/conflicts.md#L15-L15
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: C-009
  repos:
  - newsoa.jpos
  blocking: false
  ask_to: 对应领域 owner / 研发
  legacy_id: C-009
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 影响
---

# C-009 scheduler_not_wired

## 问题
scheduler_not_wired

## 现状
spring-config-job.xml 定义用户状态每日 0 点、任务生成每分钟、批次收口每 10 分钟 cron。

spring-config-configuration-job.xml 中三个 ref 均为注释，不能仅凭 bean/cron 断言生产自动启用。

## 待定
事实候选明确“任务已定义但清单未接入”；实际线上调度配置需外部核验。
