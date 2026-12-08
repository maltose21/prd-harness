---
schema_version: 1
id: BUDGET-RULE-015
type: business-rule
title: jingbean erp · common-risks · 易错点
domain: budget
tags:
- common-risks
- 易错点
- budget
- jingbean_erp:common-risks#易错点
summary: 易错点 - PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters ：豆池缓存扣减参数不完整会失败，预算链路要保证金额、业务、类型齐全。 - JingbeanServiceImpl.createCallerBusiness
  ：只建调用方不建业务关系会导致授…
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean_erp
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters ：豆池缓存扣减参数不完整会失败，预算链路要保证金额、业务、类型齐全。 - JingbeanServiceImpl.createCallerBusiness
    ：只建调用方不建业务关系会导致授…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · common-risks · 易错点

## 定义
易错点 - PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters ：豆池缓存扣减参数不完整会失败，预算链路要保证金额、业务、类型齐全。 - JingbeanServiceImpl.createCallerBusiness ：只建调用方不建业务关系会导致授…

## 结构
#### 易错点

- `PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters`：豆池缓存扣减参数不完整会失败，预算链路要保证金额、业务、类型齐全。
- `JingbeanServiceImpl.createCallerBusiness`：只建调用方不建业务关系会导致授权不可用。
- `JingbeanServiceImpl.sendPoolCompareMessage`：比对消息异步，PRD 不能承诺即时对齐。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/common-risks.md#易错点` |
