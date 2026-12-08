---
schema_version: 1
id: JOBS-RULE-009
type: business-rule
title: jbeanAccount · business-rules · T…
domain: jobs
tags:
- business-rules
- TRD-批次5-jbeanAccount
- jobs
- jbeanAccount:business-rules#TRD-批次5-jbeanAccount
summary: '[TRD-批次5-jbeanAccount] - [jbeanAccount-R007] ExpireJpeasAction.deductExpireData :过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJ…'
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount:business-rules#TRD-批次5-jbeanAccount
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: section
  trigger: TRD-批次5-jbeanAccount
  conclusion: '[TRD-批次5-jbeanAccount] - [jbeanAccount-R007] ExpireJpeasAction.deductExpireData :过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJ…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · business-rules · T…

## 定义
[TRD-批次5-jbeanAccount] - [jbeanAccount-R007] ExpireJpeasAction.deductExpireData :过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJ…

## 结构
#### [TRD-批次5-jbeanAccount]

- [jbeanAccount-R007] `ExpireJpeasAction.deductExpireData`:过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.deductExpireData,last_verified:2026-09-06)。
- [jbeanAccount-R008] `ExpireJpeasStep1Action.saveUserLastYearBalance`:年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历史口径(来源:TRD-2025-Q2-7-plus过期通知,代码已验证ExpireJpeasStep1Action.saveUserLastYearBalance,last_verified:2026-09-06)。
- [jbeanAccount-R009] `JingBeanMonthMqListener.onMessage`:月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键，重复消息应幂等处理(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证JingBeanMonthMqListener.onMessage,last_verified:2026-09-06)。
- [jbeanAccount-R010] `ExpireJpeasAction.manualDeductExpireJpeas`:人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代批量自动任务(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.manualDeductExpireJpeas,last_verified:2026-09-06)。
- [jbeanAccount-R011] `ExpireJpeasAction.failDeductExpireJpeas`:失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.failDeductExpireJpeas,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount` |
