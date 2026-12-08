---
schema_version: 1
id: SEP-OQ-001
type: open-question
title: PM-01 确认取消中转成功的适用前提及是否必须核验权益未取消；提…
domain: finance
tags:
- PM-01
- finance
- open-question
- 代码同步
summary: 后端只实现 cancel_exchange；取消中白条券在 CancelRightsAction 恢复时被直接改为兑换成功且 Saga=A；man 前端提供取消/提交/库存同步三种筛选。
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
  conflict_id: PM-01
  repos:
  - fin-point-mall
  - jd-sep
  - sep-man-fe
  commits:
  - bd614efd2
  - '070572277'
  - c34875b3
  blocking: true
  ask_to: PM
  legacy_id: PM-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51-84
- sep-man-fe/src/services/sagaTransaction.ts:47-50
gaps:
- 影响
---

# PM-01 确认取消中转成功的适用前提及是否必须核验权益未取消；提…

## 问题
确认取消中转成功的适用前提及是否必须核验权益未取消；提交和库存同步仅可查询是本期范围还是待补。

## 现状
后端只实现 cancel_exchange；取消中白条券在 CancelRightsAction 恢复时被直接改为兑换成功且 Saga=A；man 前端提供取消/提交/库存同步三种筛选。

## 待定
不得把三种事务都写成可恢复。
