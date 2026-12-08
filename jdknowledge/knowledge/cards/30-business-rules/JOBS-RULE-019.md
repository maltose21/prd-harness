---
schema_version: 1
id: JOBS-RULE-019
type: business-rule
title: jbeanAccount · common-risks · TRD…
domain: jobs
tags:
- common-risks
- TRD-批次5-jbeanAccount
- jobs
- jbeanAccount:common-risks#TRD-批次5-jbeanAccount
summary: '[TRD-批次5-jbeanAccount] - TRD-2025-Q1-02过期扣减若未保存年度/月度快照，补算时会把当前余额误当历史余额，导致过期金额偏差。 - TRD-2025-Q2-13调用方不传系统标识或domain时，营销费用无法按投放点位/触点归因。
  - TRD-其他-KSA跨境站点字段若遗漏site或…'
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/common-risks.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount:common-risks#TRD-批次5-jbeanAccount
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/common-risks.md
  legacy_line: 17
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: section
  trigger: TRD-批次5-jbeanAccount
  conclusion: '[TRD-批次5-jbeanAccount] - TRD-2025-Q1-02过期扣减若未保存年度/月度快照，补算时会把当前余额误当历史余额，导致过期金额偏差。 - TRD-2025-Q2-13调用方不传系统标识或domain时，营销费用无法按投放点位/触点归因。
    - TRD-其他-KSA跨境站点字段若遗漏site或…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · common-risks · TRD…

## 定义
[TRD-批次5-jbeanAccount] - TRD-2025-Q1-02过期扣减若未保存年度/月度快照，补算时会把当前余额误当历史余额，导致过期金额偏差。 - TRD-2025-Q2-13调用方不传系统标识或domain时，营销费用无法按投放点位/触点归因。 - TRD-其他-KSA跨境站点字段若遗漏site或…

## 结构
#### [TRD-批次5-jbeanAccount]

- TRD-2025-Q1-02过期扣减若未保存年度/月度快照，补算时会把当前余额误当历史余额，导致过期金额偏差。
- TRD-2025-Q2-13调用方不传系统标识或domain时，营销费用无法按投放点位/触点归因。
- TRD-其他-KSA跨境站点字段若遗漏site或tenantId，会把沙特业务流水混入默认站点统计。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/common-risks.md#TRD-批次5-jbeanAccount` |
