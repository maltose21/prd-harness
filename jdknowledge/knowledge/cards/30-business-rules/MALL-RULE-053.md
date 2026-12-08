---
schema_version: 1
id: MALL-RULE-053
type: business-rule
title: 恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用…
domain: mall
tags:
- 恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务
- 再用 saga_execute_plan 当前索引关联 saga_action_record 获取 actionName；终态或缺记录时返回空并跳过恢复。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga execute plan 当前索引关联 saga action record 获取 actionName；终态或缺记录时返回空并跳过恢复。
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/events.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R040
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/events.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: TransactionRepositoryImpl.findRetryNodeByTxId
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: 恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga execute plan 当前索引关联 saga action record 获取 actionName；终态或缺记录时返回空并跳过恢复。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用…

## 定义
恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga execute plan 当前索引关联 saga action record 获取 actionName；终态或缺记录时返回空并跳过恢复。

## 结构
- [fin-point-mall-R040] `TransactionRepositoryImpl.findRetryNodeByTxId`：恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga_execute_plan 当前索引关联 saga_action_record 获取 actionName；终态或缺记录时返回空并跳过恢复。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/transaction/repository/impl/TransactionRepositoryImpl.java:109#TransactionRepositoryImpl.findRetryNodeByTxId,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/events.md#代码同步2026-12-08-fin-point-mall` |
