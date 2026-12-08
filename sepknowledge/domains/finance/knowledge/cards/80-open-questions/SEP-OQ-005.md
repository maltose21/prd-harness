---
schema_version: 1
id: SEP-OQ-005
type: open-question
title: PM-05 确认另有部署装配还是本分支尚未启用。
domain: finance
tags:
- PM-05
- finance
- open-question
- 代码同步
summary: 任务生成、批次收口和用户状态同步 trigger 已定义，但 spring-config-configuration-job.xml 中对应 ref 全部注释。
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
  conflict_id: PM-05
  repos:
  - newsoa.jpos
  commits:
  - bfd4bbf0
  - 03e8fcc33252
  blocking: true
  ask_to: PM
  legacy_id: PM-05
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-job/src/main/resources/spring/spring-config-job.xml:394-429
- newsoa.jpos/jpos-soa-job/src/main/resources/spring/spring-config-job.xml:453-467
- newsoa.jpos/jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32-33
- newsoa.jpos/jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:97
gaps:
- 影响
---

# PM-05 确认另有部署装配还是本分支尚未启用。

## 问题
确认另有部署装配还是本分支尚未启用。

## 现状
任务生成、批次收口和用户状态同步 trigger 已定义，但 spring-config-configuration-job.xml 中对应 ref 全部注释。

## 待定
不得写已自动运行或已上线。
