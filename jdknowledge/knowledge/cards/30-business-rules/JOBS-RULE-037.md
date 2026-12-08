---
schema_version: 1
id: JOBS-RULE-037
type: business-rule
title: jingbean-data-work · common-risks…
domain: jobs
tags:
- common-risks
- 易错点
- jobs
- jingbean-data-work:common-risks#易错点
summary: 易错点 - IncomeExpendMqListener.checkFilterIncomeExpendMq ：过滤规则错误会导致统计漏数。 - ReRunIncomeExpendMonthServiceImpl.handle
  ：回跑需要限定月份和范围，避免覆盖正常统计。 - UserStatisticsRpcImp…
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-data-work
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - IncomeExpendMqListener.checkFilterIncomeExpendMq ：过滤规则错误会导致统计漏数。 - ReRunIncomeExpendMonthServiceImpl.handle
    ：回跑需要限定月份和范围，避免覆盖正常统计。 - UserStatisticsRpcImp…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · common-risks…

## 定义
易错点 - IncomeExpendMqListener.checkFilterIncomeExpendMq ：过滤规则错误会导致统计漏数。 - ReRunIncomeExpendMonthServiceImpl.handle ：回跑需要限定月份和范围，避免覆盖正常统计。 - UserStatisticsRpcImp…

## 结构
#### 易错点

- `IncomeExpendMqListener.checkFilterIncomeExpendMq`：过滤规则错误会导致统计漏数。
- `ReRunIncomeExpendMonthServiceImpl.handle`：回跑需要限定月份和范围，避免覆盖正常统计。
- `UserStatisticsRpcImpl.saveOrUpdateUserStatistics`：保存/更新幂等不清会导致统计重复。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/common-risks.md#易错点` |
