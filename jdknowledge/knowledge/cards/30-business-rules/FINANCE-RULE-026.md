---
schema_version: 1
id: FINANCE-RULE-026
type: business-rule
title: bean-deduction-rule · common-risk…（3）
domain: finance
tags:
- common-risks
- TRD-批次3-bean-deduction-rule
- finance
- bean-deduction-rule:common-risks#TRD-批次3-bean-deduction-rule
summary: '[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口： calculationMode=2 与全球购 isOverseaPurchase=1 互斥，若未拦截会产生订单可用豆误算。
  - TRD-2025-Q1-07-送礼京豆自测：部分SKU命中黑名单时订单可用豆可能…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/common-risks.md#TRD-批次3-bean-deduction-rule
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:common-risks#TRD-批次3-bean-deduction-rule
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/common-risks.md
  legacy_line: 16
  legacy_end_line: 23
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: bean-deduction-rule
  rule_type: section
  trigger: TRD-批次3-bean-deduction-rule
  conclusion: '[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口： calculationMode=2 与全球购 isOverseaPurchase=1 互斥，若未拦截会产生订单可用豆误算。
    - TRD-2025-Q1-07-送礼京豆自测：部分SKU命中黑名单时订单可用豆可能…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · common-risk…（3）

## 定义
[TRD-批次3-bean-deduction-rule] - TRD-2025-Q1-07-送礼京豆接口： calculationMode=2 与全球购 isOverseaPurchase=1 互斥，若未拦截会产生订单可用豆误算。 - TRD-2025-Q1-07-送礼京豆自测：部分SKU命中黑名单时订单可用豆可能…

## 结构
#### [TRD-批次3-bean-deduction-rule]

- TRD-2025-Q1-07-送礼京豆接口：`calculationMode=2`与全球购`isOverseaPurchase=1`互斥，若未拦截会产生订单可用豆误算。
- TRD-2025-Q1-07-送礼京豆自测：部分SKU命中黑名单时订单可用豆可能为0，PRD需区分“规则不可用”和“余额不足”。
- TRD-2025-Q2-5-店铺维度抵扣屏蔽：店铺屏蔽配置若只改页面不改规则表达式，会导致管理端可见但SDK不生效。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽：全部SKU命中店铺屏蔽时应返回`0032`，若只过滤部分SKU会造成用户可用豆展示误差。
- TRD-2025-Q3-15-小额灵活抵扣：实物启用金额支持两位小数后，金额单位和舍入规则必须明确，否则会造成分/元误差。
- TRD-2025-Q4-抵扣问题修复：抵扣问题修复涉及多应用联动，若只验SDK不验jingbean-core调用方会遗漏4合1接口兼容风险。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/common-risks.md#TRD-批次3-bean-deduction-rule` |
