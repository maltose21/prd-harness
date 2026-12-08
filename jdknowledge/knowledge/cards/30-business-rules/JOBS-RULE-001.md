---
schema_version: 1
id: JOBS-RULE-001
type: business-rule
title: jbeanAccount · business-rules · 业…
domain: jobs
tags:
- business-rules
- 业务规则要点
- jobs
- jbeanAccount:business-rules#业务规则要点
summary: 业务规则要点 - [jbeanAccount-R001] ExpireJpeasAction.deductExpireData ：过期数据计算和扣除是工具动作，执行前必须明确批次和范围(last verified:2026-11-02)。
  - [jbeanAccount-R002] ExpireJpeasAction…
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jbeanAccount
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jbeanAccount-R001] ExpireJpeasAction.deductExpireData ：过期数据计算和扣除是工具动作，执行前必须明确批次和范围(last verified:2026-11-02)。
    - [jbeanAccount-R002] ExpireJpeasAction…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · business-rules · 业…

## 定义
业务规则要点 - [jbeanAccount-R001] ExpireJpeasAction.deductExpireData ：过期数据计算和扣除是工具动作，执行前必须明确批次和范围(last verified:2026-11-02)。 - [jbeanAccount-R002] ExpireJpeasAction…

## 结构
#### 业务规则要点

- [jbeanAccount-R001] `ExpireJpeasAction.deductExpireData`：过期数据计算和扣除是工具动作，执行前必须明确批次和范围(last_verified:2026-11-02)。
- [jbeanAccount-R002] `ExpireJpeasAction.rollbackeDeductExpireJpeas`：已扣过期京豆可回滚，但需要按原扣减批次处理(last_verified:2026-11-02)。
- [jbeanAccount-R003] `ExpireJpeasStep1Action.queryUserLastYearBalance`：工具可查询去年用户余额，年度过期依赖历史余额快照(last_verified:2026-11-02)。
- [jbeanAccount-R004] `ExpireJpeasStep1Action.saveUserLastYearBalance`：去年余额需要先保存，不能直接按当前余额扣过期(last_verified:2026-11-02)。
- [jbeanAccount-R005] `ExpireJpeasToolAction.saveUserMonthBalance`：月度余额也会保存，补算需求要说明月份(last_verified:2026-11-02)。
- [jbeanAccount-R006] `ValidRule24Action.saveExpireUser`：取模规则用户验证需要库表索引，批处理拆分需按库表范围执行(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#业务规则要点` |
