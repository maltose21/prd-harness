---
schema_version: 1
id: SEP-RULE-010
type: business-rule
title: B-FIN-01 shop-api 新增积压查询、单事务/单库/动…
domain: finance
tags:
- B-FIN-01
- fin-point-mall
- business-rule
- 代码同步
- finance
summary: shop-api 新增积压查询、单事务/单库/动态分片/全库恢复；跨库并发归并，默认及最大50，支持事务类型、兑换单、积压分钟和游标。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L329-L329
- applications/exchange/knowledge/responsibilities.md#L56-L56
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-FIN-01
  repo: fin-point-mall
  commit:
  - b097c0762
  - 8bcb5da98
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: shop-api 新增积压查询、单事务/单库/动态分片/全库恢复；跨库并发归并，默认及最大50，支持事务类型、兑换单、积压分钟和游标。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-FIN-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fin-point-mall/fin-pointmall-client/fin-pointmall-shop-api/src/main/java/com/jd/fin/pointmall/shop/exchange/api/ExchangeOrderRecoveryApi.java:8-37
- fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:52-107
gaps:
- 动作
---

# B-FIN-01 shop-api 新增积压查询、单事务/单库/动…

## 定义
shop-api 新增积压查询、单事务/单库/动态分片/全库恢复；跨库并发归并，默认及最大50，支持事务类型、兑换单、积压分钟和游标。

## 结构
shop-api 新增积压查询、单事务/单库/动态分片/全库恢复；跨库并发归并，默认及最大50，支持事务类型、兑换单、积压分钟和游标。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L329-L329` |
