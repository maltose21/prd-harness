---
schema_version: 1
id: JOBS-RULE-118
type: business-rule
title: points-expire · common-risks · 易错点
domain: jobs
tags:
- common-risks
- 易错点
- jobs
- points-expire:common-risks#易错点
summary: 易错点 - UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansHandler ：批量扣减失败必须进入重试，不可静默跳过。 - UserBalanceContrastTaskServiceImpl.contrastHandler
  ：账本与年度表差异需对账…
confidence: tentative
source_refs:
- applications/points-expire/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire:common-risks#易错点
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: points-expire
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansHandler ：批量扣减失败必须进入重试，不可静默跳过。 - UserBalanceContrastTaskServiceImpl.contrastHandler
    ：账本与年度表差异需对账…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# points-expire · common-risks · 易错点

## 定义
易错点 - UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansHandler ：批量扣减失败必须进入重试，不可静默跳过。 - UserBalanceContrastTaskServiceImpl.contrastHandler ：账本与年度表差异需对账…

## 结构
#### 易错点

- `UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansHandler`：批量扣减失败必须进入重试，不可静默跳过。
- `UserBalanceContrastTaskServiceImpl.contrastHandler`：账本与年度表差异需对账，否则影响过期准确性。
- `UserExpireBeansDeductHandler.buildConsumeRequest`：过期扣减是消费动作，需具备幂等/流水号。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/common-risks.md#易错点` |
