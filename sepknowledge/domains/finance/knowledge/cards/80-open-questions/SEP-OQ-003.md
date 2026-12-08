---
schema_version: 1
id: SEP-OQ-003
type: open-question
title: PM-03 确认上游100与下游93哪个是统一契约、由哪层收口，以…
domain: finance
tags:
- PM-03
- finance
- open-question
- 代码同步
summary: marketingbeans 交易号改为字符93上限；newadmin 上传仍按拼接字符100；newsoa 批次 SN 还拼活动、批次、PIN、备注。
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
  conflict_id: PM-03
  repos:
  - marketingbeans
  - newadmin.jpos
  - newsoa.jpos
  commits:
  - 10fea262e579
  - 8ee831ad1d
  - 03e8fcc33252
  blocking: true
  ask_to: PM
  legacy_id: PM-03
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- marketingbeans/marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:75-80
- newadmin.jpos/jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:19
- newadmin.jpos/jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:52
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:304-325
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309-331
gaps:
- 影响
---

# PM-03 确认上游100与下游93哪个是统一契约、由哪层收口，以…

## 问题
确认上游100与下游93哪个是统一契约、由哪层收口，以及存量提示和重试如何处理。

## 现状
marketingbeans 交易号改为字符93上限；newadmin 上传仍按拼接字符100；newsoa 批次 SN 还拼活动、批次、PIN、备注。

## 待定
不得自行统一成93或100。
