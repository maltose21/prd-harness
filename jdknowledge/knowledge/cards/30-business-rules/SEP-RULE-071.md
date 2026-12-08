---
schema_version: 1
id: SEP-RULE-071
type: business-rule
title: jd-sep · data-model · TRD-批次5-jd-…
domain: sep
tags:
- data-model
- TRD-批次5-jd-sep
- sep
- jd-sep:data-model#TRD-批次5-jd-sep
summary: '[TRD-批次5-jd-sep] - TRD-2025-Q1-10洗豆请求至少需要pin、businessId、来源积分类型、兑换数量和业务流水号，缺少这些字段无法定位兑换/回滚责任方。 - TRD-2026-H2-14 se
  customer唯一性由 business type + user pin 表达，同一业务…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/data-model.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:data-model#TRD-批次5-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/data-model.md
  legacy_line: 26
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jd-sep
  rule_type: section
  trigger: TRD-批次5-jd-sep
  conclusion: '[TRD-批次5-jd-sep] - TRD-2025-Q1-10洗豆请求至少需要pin、businessId、来源积分类型、兑换数量和业务流水号，缺少这些字段无法定位兑换/回滚责任方。 - TRD-2026-H2-14
    se customer唯一性由 business type + user pin 表达，同一业务…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · data-model · TRD-批次5-jd-…

## 定义
[TRD-批次5-jd-sep] - TRD-2025-Q1-10洗豆请求至少需要pin、businessId、来源积分类型、兑换数量和业务流水号，缺少这些字段无法定位兑换/回滚责任方。 - TRD-2026-H2-14 se customer唯一性由 business type + user pin 表达，同一业务…

## 结构
#### [TRD-批次5-jd-sep]

- TRD-2025-Q1-10洗豆请求至少需要pin、businessId、来源积分类型、兑换数量和业务流水号，缺少这些字段无法定位兑换/回滚责任方。
- TRD-2026-H2-14 se_customer唯一性由`business_type + user_pin`表达，同一业务身份同一用户重复插入应视为幂等场景处理。
- TRD-2025-Q1-10挽单验资依赖用户积分余额、扣减积分值和业务身份字段，PRD新增字段时需说明是否参与验资计算。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/data-model.md#TRD-批次5-jd-sep` |
