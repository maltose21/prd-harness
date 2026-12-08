---
schema_version: 1
id: JOBS-RULE-041
type: business-rule
title: jingbean-data-work · data-model ·…（2）
domain: jobs
tags:
- data-model
- 状态/枚举
- jobs
- jingbean-data-work:data-model#状态/枚举
summary: 状态/枚举 - [E001]IncomeExpendHandlerMessageTypeEn：收支消息类型 (last verified:2026-11-02)。 - [E002]MarketingBeansResultEn：营销豆处理结果
  (last verified:2026-11-02)。 - [E003]Ji…
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/data-model.md#状态/枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:data-model#状态/枚举
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/data-model.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-data-work
  rule_type: section
  trigger: 状态/枚举
  conclusion: 状态/枚举 - [E001]IncomeExpendHandlerMessageTypeEn：收支消息类型 (last verified:2026-11-02)。 - [E002]MarketingBeansResultEn：营销豆处理结果
    (last verified:2026-11-02)。 - [E003]Ji…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · data-model ·…（2）

## 定义
状态/枚举 - [E001]IncomeExpendHandlerMessageTypeEn：收支消息类型 (last verified:2026-11-02)。 - [E002]MarketingBeansResultEn：营销豆处理结果 (last verified:2026-11-02)。 - [E003]Ji…

## 结构
#### 状态/枚举

- [E001]IncomeExpendHandlerMessageTypeEn：收支消息类型 (last_verified:2026-11-02)。
- [E002]MarketingBeansResultEn：营销豆处理结果 (last_verified:2026-11-02)。
- [E003]JimdbKeyEn/[E004]UmpKeyEn：缓存和监控 key (last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/data-model.md#状态/枚举` |
