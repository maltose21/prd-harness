---
schema_version: 1
id: MALL-INT-006
type: integration
title: fin-point-mall · capabilities · 代…
domain: mall
tags:
- capabilities
- 代码同步2026-12-08-fin-point-mall
- mall
- fin-point-mall:capabilities#代码同步2026-12-08-fin-point-mall
summary: '[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R033] ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions ：新增异常兑换单恢复服务：支持积压
  Saga 游标分页查询，以及单事务、指定库、动态分库、全库四…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/capabilities.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:capabilities#代码同步2026-12-08-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/capabilities.md
  legacy_line: 43
  legacy_end_line: 45
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  upstream: fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · capabilities · 代…

## 定义
[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R033] ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions ：新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四…

## 结构
#### [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R033] `ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions`：新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四种恢复入口。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/api/impl/ExchangeOrderRecoveryApiImpl.java:47#ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/capabilities.md#代码同步2026-12-08-fin-point-mall` |
