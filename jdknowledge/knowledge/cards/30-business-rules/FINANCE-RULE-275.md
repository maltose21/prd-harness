---
schema_version: 1
id: FINANCE-RULE-275
type: business-rule
title: pop-bean · data-model · 状态/枚举
domain: finance
tags:
- data-model
- 状态/枚举
- finance
- pop-bean:data-model#状态/枚举
summary: 状态/枚举 - [E001]BeanAccStatus：商家账户状态 (last verified:2026-11-02)。 - [E002]BeanPlanSendRule/[E003]BeanPlanRiskLevel：发豆计划规则与风险等级
  (last verified:2026-11-02)。 - [E004…
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/data-model.md#状态/枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean:data-model#状态/枚举
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/data-model.md
  legacy_line: 11
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean
  rule_type: section
  trigger: 状态/枚举
  conclusion: 状态/枚举 - [E001]BeanAccStatus：商家账户状态 (last verified:2026-11-02)。 - [E002]BeanPlanSendRule/[E003]BeanPlanRiskLevel：发豆计划规则与风险等级
    (last verified:2026-11-02)。 - [E004…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · data-model · 状态/枚举

## 定义
状态/枚举 - [E001]BeanAccStatus：商家账户状态 (last verified:2026-11-02)。 - [E002]BeanPlanSendRule/[E003]BeanPlanRiskLevel：发豆计划规则与风险等级 (last verified:2026-11-02)。 - [E004…

## 结构
#### 状态/枚举

- [E001]BeanAccStatus：商家账户状态 (last_verified:2026-11-02)。
- [E002]BeanPlanSendRule/[E003]BeanPlanRiskLevel：发豆计划规则与风险等级 (last_verified:2026-11-02)。
- [E004]BeanLogType/[E005]SendResultType：操作日志和发送结果 (last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/data-model.md#状态/枚举` |
