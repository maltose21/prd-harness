---
schema_version: 1
id: JOBS-RULE-011
type: business-rule
title: 年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历…
domain: jobs
tags:
- 年度过期计算先保存去年余额快照
- 后续扣除与统计不能用实时余额替代历史口径
- 台账
- 明细
- 流水
- 查询
- expire
- balance
summary: 年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历史口径
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount-R008
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasStep1Action.saveUserLastYearBalance
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: rule
  trigger: TRD-批次5-jbeanAccount
  conclusion: 年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历史口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历…

## 定义
年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历史口径

## 结构
- [jbeanAccount-R008] `ExpireJpeasStep1Action.saveUserLastYearBalance`:年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历史口径(来源:TRD-2025-Q2-7-plus过期通知,代码已验证ExpireJpeasStep1Action.saveUserLastYearBalance,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount` |
