---
schema_version: 1
id: SEP-OQ-002
type: open-question
title: PM-02 确认预期60分钟还是3600分钟，并补实际配置。
domain: finance
tags:
- PM-02
- finance
- open-question
- 代码同步
summary: getStuckDuration 缺省返回3600，SQL按分钟解释；注释写默认1h（3600分钟），实际 DUCC 不在仓内。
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
  conflict_id: PM-02
  repos:
  - fin-point-mall
  commits:
  - 713c38c77
  blocking: true
  ask_to: PM
  legacy_id: PM-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:704-710
- fin-point-mall/fin-pointmall-infra-impl/src/main/resources/com/jd/fin/pointmall/infra/exchange/mapper/BusinessActivityMapper.xml:140-142
gaps:
- 影响
---

# PM-02 确认预期60分钟还是3600分钟，并补实际配置。

## 问题
确认预期60分钟还是3600分钟，并补实际配置。

## 现状
getStuckDuration 缺省返回3600，SQL按分钟解释；注释写默认1h（3600分钟），实际 DUCC 不在仓内。

## 待定
不得写成默认1小时。
