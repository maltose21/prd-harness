---
schema_version: 1
id: FINANCE-RULE-266
type: business-rule
title: POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，P…
domain: finance
tags:
- POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换
- PRD需写清统计源口径
- POP商家
- 商家京豆
- 发放计划
- 商家账户
- 回收
- 充值
summary: POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/business-rules.md#TRD-批次4-pop-bean
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-R007
  legacy_type: rule
  legacy_path: applications/pop-bean/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDetailOperationImpl.calEsDetailByPlanId
  source: TRD-批次4
  repo: pop-bean
  rule_type: rule
  trigger: TRD-批次4-pop-bean
  conclusion: POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，P…

## 定义
POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径

## 结构
- [pop-bean-R007] `BeanDetailOperationImpl.calEsDetailByPlanId`：POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径(来源:TRD-2025-其他-pop大表治理,代码已验证BeanDetailOperationImpl.calEsDetailByPlanId,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/business-rules.md#TRD-批次4-pop-bean` |
