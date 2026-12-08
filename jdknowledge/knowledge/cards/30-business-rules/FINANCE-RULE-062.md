---
schema_version: 1
id: FINANCE-RULE-062
type: business-rule
title: jifen-soa · data-model · 关键数据对象
domain: finance
tags:
- data-model
- 关键数据对象
- finance
- jifen-soa:data-model#关键数据对象
summary: 关键数据对象 - JPeasEntity：京豆发放/扣减请求的核心业务对象。 - TransactionDetailEntity/JingbeanDetailEntity：京豆交易流水与用户可见明细。 - UserAccountEntity：用户京豆账户余额。
  - ActivityRule/ActivityCostB…
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/data-model.md#关键数据对象
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:data-model#关键数据对象
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 5
  legacy_end_line: 11
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  rule_type: section
  trigger: 关键数据对象
  conclusion: 关键数据对象 - JPeasEntity：京豆发放/扣减请求的核心业务对象。 - TransactionDetailEntity/JingbeanDetailEntity：京豆交易流水与用户可见明细。 - UserAccountEntity：用户京豆账户余额。
    - ActivityRule/ActivityCostB…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · data-model · 关键数据对象

## 定义
关键数据对象 - JPeasEntity：京豆发放/扣减请求的核心业务对象。 - TransactionDetailEntity/JingbeanDetailEntity：京豆交易流水与用户可见明细。 - UserAccountEntity：用户京豆账户余额。 - ActivityRule/ActivityCostB…

## 结构
#### 关键数据对象

- JPeasEntity：京豆发放/扣减请求的核心业务对象。
- TransactionDetailEntity/JingbeanDetailEntity：京豆交易流水与用户可见明细。
- UserAccountEntity：用户京豆账户余额。
- ActivityRule/ActivityCostBelongEntity：活动规则与费用归属。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#关键数据对象` |
