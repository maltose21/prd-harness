---
schema_version: 1
id: SEP-RULE-001
type: business-rule
title: B-JD-01 新增积压 Saga 游标查询和单事务手动恢复入口，…
domain: finance
tags:
- B-JD-01
- jd-sep
- business-rule
- 代码同步
- finance
summary: 新增积压 Saga 游标查询和单事务手动恢复入口，转发 fin-point-mall；默认10条、上限50，业务成功码与恢复布尔值分开。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L303-L303
- applications/exchange/knowledge/responsibilities.md#L55-L55
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-01
  repo: jd-sep
  commit:
  - '2313604472'
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增积压 Saga 游标查询和单事务手动恢复入口，转发 fin-point-mall；默认10条、上限50，业务成功码与恢复布尔值分开。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-web-man/src/main/java/com/jd/sep/man/api/controller/pointmall/ExchangeOrderRecoveryController.java:44-150
gaps:
- 动作
---

# B-JD-01 新增积压 Saga 游标查询和单事务手动恢复入口，…

## 定义
新增积压 Saga 游标查询和单事务手动恢复入口，转发 fin-point-mall；默认10条、上限50，业务成功码与恢复布尔值分开。

## 结构
新增积压 Saga 游标查询和单事务手动恢复入口，转发 fin-point-mall；默认10条、上限50，业务成功码与恢复布尔值分开。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L303-L303` |
