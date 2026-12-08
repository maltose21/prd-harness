---
schema_version: 1
id: SEP-RULE-008
type: business-rule
title: B-JD-08 所有业务组和 ERP 订单类型默认传 canLoc…
domain: finance
tags:
- B-JD-08
- jd-sep
- business-rule
- 代码同步
- finance
summary: 所有业务组和 ERP 订单类型默认传 canLocateQqdSite=0；can.locate.qqd.site.enable=false 可停止构建该入参。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L324-L324
- applications/exchange/knowledge/common-risks.md#L39-L39
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-08
  repo: jd-sep
  commit:
  - 87dda5e046
  - e2c8248fb7
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 所有业务组和 ERP 订单类型默认传 canLocateQqdSite=0；can.locate.qqd.site.enable=false 可停止构建该入参。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-08
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:296-356
- jd-sep/jd-sep-domain/src/main/java/com/jd/sep/domain/config/SepConfig.java:3165-3178
gaps:
- 动作
---

# B-JD-08 所有业务组和 ERP 订单类型默认传 canLoc…

## 定义
所有业务组和 ERP 订单类型默认传 canLocateQqdSite=0；can.locate.qqd.site.enable=false 可停止构建该入参。

## 结构
所有业务组和 ERP 订单类型默认传 canLocateQqdSite=0；can.locate.qqd.site.enable=false 可停止构建该入参。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L324-L324` |
