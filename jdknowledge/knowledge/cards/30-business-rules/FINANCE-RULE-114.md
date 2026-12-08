---
schema_version: 1
id: FINANCE-RULE-114
type: business-rule
title: TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆…
domain: finance
tags:
- TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除
- 试算接口需识别试
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除，试算接口需识别试金石标并拆分普通豆/营销豆到sku或子品维度；PRD需明确组套拆分口径
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次6-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R020
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  code_anchor: '[无代码锚点,业务规则]'
  source: TRD-批次6
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次6-jingbean-core
  conclusion: TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除，试算接口需识别试金石标并拆分普通豆/营销豆到sku或子品维度；PRD需明确组套拆分口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆…

## 定义
TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除，试算接口需识别试金石标并拆分普通豆/营销豆到sku或子品维度；PRD需明确组套拆分口径

## 结构
- [jingbean-core-R020] TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除，试算接口需识别试金石标并拆分普通豆/营销豆到sku或子品维度；PRD需明确组套拆分口径(来源:TRD-2025-Q3-22-包销3.0新架构,业务描述未代码确认,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次6-jingbean-core` |
