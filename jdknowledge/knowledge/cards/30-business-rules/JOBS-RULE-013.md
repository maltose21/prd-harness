---
schema_version: 1
id: JOBS-RULE-013
type: business-rule
title: 人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代…
domain: jobs
tags:
- 人工扣过期京豆入口必须限定pin
- 适用于小范围补偿/修复
- 不能替代批量自动任务
- 余额
- 台账
- 明细
- 流水
- 查询
summary: 人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代批量自动任务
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
  legacy_id: jbeanAccount-R010
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasAction.manualDeductExpireJpeas
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: rule
  trigger: TRD-批次5-jbeanAccount
  conclusion: 人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代批量自动任务
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代…

## 定义
人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代批量自动任务

## 结构
- [jbeanAccount-R010] `ExpireJpeasAction.manualDeductExpireJpeas`:人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代批量自动任务(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.manualDeductExpireJpeas,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount` |
