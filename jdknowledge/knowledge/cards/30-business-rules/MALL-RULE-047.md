---
schema_version: 1
id: MALL-RULE-047
type: business-rule
title: fin-point-mall · common-risks · 代…
domain: mall
tags:
- common-risks
- 代码同步2026-12-08-fin-point-mall
- mall
- fin-point-mall:common-risks#代码同步2026-12-08-fin-point-mall
summary: '[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R039] TransactionOrderServiceImpl.updateOrderStatus ：订单状态与 Saga
  状态更新中，任一更新未达预期不再只返回 false，而是抛 RuntimeExceptio…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/common-risks.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:common-risks#代码同步2026-12-08-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/common-risks.md
  legacy_line: 33
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  rule_type: section
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: '[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R039] TransactionOrderServiceImpl.updateOrderStatus ：订单状态与
    Saga 状态更新中，任一更新未达预期不再只返回 false，而是抛 RuntimeExceptio…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · common-risks · 代…

## 定义
[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R039] TransactionOrderServiceImpl.updateOrderStatus ：订单状态与 Saga 状态更新中，任一更新未达预期不再只返回 false，而是抛 RuntimeExceptio…

## 结构
#### [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R039] `TransactionOrderServiceImpl.updateOrderStatus`：订单状态与 Saga 状态更新中，任一更新未达预期不再只返回 false，而是抛 RuntimeException 触发事务失败，避免调用方把部分更新当成功。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/transaction/service/impl/TransactionOrderServiceImpl.java:83#TransactionOrderServiceImpl.updateOrderStatus,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/common-risks.md#代码同步2026-12-08-fin-point-mall` |
