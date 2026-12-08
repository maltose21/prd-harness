---
schema_version: 1
id: FINANCE-RULE-180
type: business-rule
title: marketingbeans · data-model · 状态/…
domain: finance
tags:
- data-model
- 状态/枚举
- finance
- marketingbeans:data-model#状态/枚举
summary: 状态/枚举 - [E001]DeductionTaskStatus：扣减/回滚任务状态 (last verified:2026-11-02)。 - [E002]MarketingTaskTableEnum/[E003]MarketingTaskShadowTableEnum：任务分表与影子表
  (last verifi…
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/data-model.md#状态/枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:data-model#状态/枚举
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/data-model.md
  legacy_line: 11
  legacy_end_line: 15
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: marketingbeans
  rule_type: section
  trigger: 状态/枚举
  conclusion: 状态/枚举 - [E001]DeductionTaskStatus：扣减/回滚任务状态 (last verified:2026-11-02)。 - [E002]MarketingTaskTableEnum/[E003]MarketingTaskShadowTableEnum：任务分表与影子表
    (last verifi…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · data-model · 状态/…

## 定义
状态/枚举 - [E001]DeductionTaskStatus：扣减/回滚任务状态 (last verified:2026-11-02)。 - [E002]MarketingTaskTableEnum/[E003]MarketingTaskShadowTableEnum：任务分表与影子表 (last verifi…

## 结构
#### 状态/枚举

- [E001]DeductionTaskStatus：扣减/回滚任务状态 (last_verified:2026-11-02)。
- [E002]MarketingTaskTableEnum/[E003]MarketingTaskShadowTableEnum：任务分表与影子表 (last_verified:2026-11-02)。
- [E004]DetailTypeEnum/[E005]JposResultEn：流水类型和处理结果 (last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/data-model.md#状态/枚举` |
