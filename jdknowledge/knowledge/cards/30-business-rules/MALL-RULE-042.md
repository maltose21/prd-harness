---
schema_version: 1
id: MALL-RULE-042
type: business-rule
title: 新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事…
domain: mall
tags:
- 新增异常兑换单恢复服务：支持积压 Saga 游标分页查询
- 以及单事务、指定库、动态分库、全库四种恢复入口。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四种恢复入口。
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/capabilities.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R033
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/capabilities.md
  legacy_line: 45
  legacy_end_line: 45
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: 新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四种恢复入口。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事…

## 定义
新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四种恢复入口。

## 结构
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
