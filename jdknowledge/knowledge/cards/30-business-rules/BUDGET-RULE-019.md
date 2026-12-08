---
schema_version: 1
id: BUDGET-RULE-019
type: business-rule
title: jingbean erp · data-model · 状态/枚举
domain: budget
tags:
- data-model
- 状态/枚举
- budget
- jingbean_erp:data-model#状态/枚举
summary: 状态/枚举 - [E001]ActivityAuditStatus/[E002]ActivityStatus：活动审核和活动状态 (last verified:2026-11-02)。 - [E003]ExpireSettingTypeEn/[E004]ExpireUnitEn：过期设置类型和单位
  (last ver…
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/data-model.md#状态/枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp:data-model#状态/枚举
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/data-model.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean_erp
  rule_type: section
  trigger: 状态/枚举
  conclusion: 状态/枚举 - [E001]ActivityAuditStatus/[E002]ActivityStatus：活动审核和活动状态 (last verified:2026-11-02)。 - [E003]ExpireSettingTypeEn/[E004]ExpireUnitEn：过期设置类型和单位
    (last ver…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · data-model · 状态/枚举

## 定义
状态/枚举 - [E001]ActivityAuditStatus/[E002]ActivityStatus：活动审核和活动状态 (last verified:2026-11-02)。 - [E003]ExpireSettingTypeEn/[E004]ExpireUnitEn：过期设置类型和单位 (last ver…

## 结构
#### 状态/枚举

- [E001]ActivityAuditStatus/[E002]ActivityStatus：活动审核和活动状态 (last_verified:2026-11-02)。
- [E003]ExpireSettingTypeEn/[E004]ExpireUnitEn：过期设置类型和单位 (last_verified:2026-11-02)。
- [E005]InterfaceAuthorityEn：接口权限状态 (last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/data-model.md#状态/枚举` |
