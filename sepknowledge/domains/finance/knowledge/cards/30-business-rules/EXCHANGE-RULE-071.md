---
schema_version: 1
id: EXCHANGE-RULE-071
type: business-rule
title: 异常 Saga 查询与分范围恢复执行（B-FIN-01）
domain: exchange
tags:
- 兑换
- exchange
- exchange-responsibilities-010
summary: 异常 Saga 查询与分范围恢复执行（B-FIN-01） [arch:fin-point-mall] 新架构提供积压查询及单事务、单库、动态分片、全库恢复契约；跨库查询并发归并，默认及最大 50 条，支持事务类型、兑换单、积压分钟和游标
  [from:代码] fin-point-mall @ b097c0762 , 8…
confidence: tentative
source_refs:
- applications/exchange/knowledge/responsibilities.md#2026-12-08 运维与查询职责增量
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-responsibilities-010
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/responsibilities.md
  legacy_line: 56
  legacy_end_line: 56
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 2026-12-08 运维与查询职责增量
  conclusion: 异常 Saga 查询与分范围恢复执行（B-FIN-01） [arch:fin-point-mall] 新架构提供积压查询及单事务、单库、动态分片、全库恢复契约；跨库查询并发归并，默认及最大 50 条，支持事务类型、兑换单、积压分钟和游标
    [from:代码] fin-point-mall @ b097c0762 , 8…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 异常 Saga 查询与分范围恢复执行（B-FIN-01）

## 定义
异常 Saga 查询与分范围恢复执行（B-FIN-01） [arch:fin-point-mall] 新架构提供积压查询及单事务、单库、动态分片、全库恢复契约；跨库查询并发归并，默认及最大 50 条，支持事务类型、兑换单、积压分钟和游标 [from:代码] fin-point-mall @ b097c0762 , 8…

## 结构
| 异常 Saga 查询与分范围恢复执行（B-FIN-01） | `[arch:fin-point-mall]` | 新架构提供积压查询及单事务、单库、动态分片、全库恢复契约；跨库查询并发归并，默认及最大 50 条，支持事务类型、兑换单、积压分钟和游标 | [from:代码] fin-point-mall @ `b097c0762`,`8bcb5da98` `ExchangeOrderRecoveryApi.java:8-37`；`ExchangeOrderRecoveryDomainService.java:52-107` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/responsibilities.md#2026-12-08 运维与查询职责增量` |
