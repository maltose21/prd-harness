---
schema_version: 1
id: JOBS-RULE-017
type: business-rule
title: jbeanAccount · common-risks · 易错点
domain: jobs
tags:
- common-risks
- 易错点
- jobs
- jbeanAccount:common-risks#易错点
summary: 易错点 - ValidRule24Action.saveExpireUser ：库表索引配置错误会漏扣或重复扣。 - ExpireJpeasAction.rollbackeDeductExpireJpeas ：回滚必须按原批次，不能按用户余额反推。
  - ExpireJpeasStep1Action.saveUserL…
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jbeanAccount
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - ValidRule24Action.saveExpireUser ：库表索引配置错误会漏扣或重复扣。 - ExpireJpeasAction.rollbackeDeductExpireJpeas ：回滚必须按原批次，不能按用户余额反推。
    - ExpireJpeasStep1Action.saveUserL…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · common-risks · 易错点

## 定义
易错点 - ValidRule24Action.saveExpireUser ：库表索引配置错误会漏扣或重复扣。 - ExpireJpeasAction.rollbackeDeductExpireJpeas ：回滚必须按原批次，不能按用户余额反推。 - ExpireJpeasStep1Action.saveUserL…

## 结构
#### 易错点

- `ValidRule24Action.saveExpireUser`：库表索引配置错误会漏扣或重复扣。
- `ExpireJpeasAction.rollbackeDeductExpireJpeas`：回滚必须按原批次，不能按用户余额反推。
- `ExpireJpeasStep1Action.saveUserLastYearBalance`：历史余额快照缺失会导致过期计算不可追溯。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/common-risks.md#易错点` |
