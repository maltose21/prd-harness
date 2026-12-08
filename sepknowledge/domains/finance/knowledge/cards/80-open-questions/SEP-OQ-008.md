---
schema_version: 1
id: SEP-OQ-008
type: open-question
title: PM-08 逐条确认账号、余额、阈值和接口异常等对外文案。
domain: finance
tags:
- PM-08
- finance
- open-question
- 代码同步
summary: ETargetIssueFailReason.showText 注释仍写待产品确认，代码已用于明细和导出。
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
  conflict_id: PM-08
  repos:
  - newadmin.jpos
  - newsoa.jpos
  commits:
  - 7fcc5c52a
  blocking: true
  ask_to: PM
  legacy_id: PM-08
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueFailReason.java:14-50
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:209-225
gaps:
- 影响
---

# PM-08 逐条确认账号、余额、阈值和接口异常等对外文案。

## 问题
逐条确认账号、余额、阈值和接口异常等对外文案。

## 现状
ETargetIssueFailReason.showText 注释仍写待产品确认，代码已用于明细和导出。

## 待定
不得把当前字面量标成已审文案。
