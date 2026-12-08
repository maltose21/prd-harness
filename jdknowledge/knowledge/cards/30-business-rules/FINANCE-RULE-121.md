---
schema_version: 1
id: FINANCE-RULE-121
type: business-rule
title: jingbean-core · common-risks · 易错点
domain: finance
tags:
- common-risks
- 易错点
- finance
- jingbean-core:common-risks#易错点
summary: 易错点 - JingbeanBaseServiceImpl.checkBeanBalanceParam ：余额查询参数缺失会失败，PRD 不能省略 pin/业务来源等必要条件。 - RuleQueryApiImpl.buildCacheKey
  ：规则缓存 key 与站点渠道有关，跨渠道修改要考虑缓存污染。 - Jin…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-core
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - JingbeanBaseServiceImpl.checkBeanBalanceParam ：余额查询参数缺失会失败，PRD 不能省略 pin/业务来源等必要条件。 - RuleQueryApiImpl.buildCacheKey
    ：规则缓存 key 与站点渠道有关，跨渠道修改要考虑缓存污染。 - Jin…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · common-risks · 易错点

## 定义
易错点 - JingbeanBaseServiceImpl.checkBeanBalanceParam ：余额查询参数缺失会失败，PRD 不能省略 pin/业务来源等必要条件。 - RuleQueryApiImpl.buildCacheKey ：规则缓存 key 与站点渠道有关，跨渠道修改要考虑缓存污染。 - Jin…

## 结构
#### 易错点

- `JingbeanBaseServiceImpl.checkBeanBalanceParam`：余额查询参数缺失会失败，PRD 不能省略 pin/业务来源等必要条件。
- `RuleQueryApiImpl.buildCacheKey`：规则缓存 key 与站点渠道有关，跨渠道修改要考虑缓存污染。
- `JingBeanDeductionFacade.deductionRuleCalcAndSplit`：SKU 维度拆分是资损关键，不能只验整单金额。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/common-risks.md#易错点` |
