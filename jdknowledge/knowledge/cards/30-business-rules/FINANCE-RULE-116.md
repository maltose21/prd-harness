---
schema_version: 1
id: FINANCE-RULE-116
type: business-rule
title: 抵扣拆分支持费项维度三级拆分，费项口径PRD需写清边界
domain: finance
tags:
- 抵扣拆分支持费项维度三级拆分
- 费项口径PRD需写清边界
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列表(费项类型/金额/uuid)，费项金额非正不参与拆分，无费项的SKU跳过费项拆分仍返回SKU级结果，拆分结果每个SKU金额带费项明细清单；涉及费项口径(如券/豆混抵、价格分摊)的PRD必须写清费项拆分边…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R021
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleBaseService.splitBeanToSingleSku
  source: code
  repo: jingbean-core
  rule_type: rule
  trigger: 代码同步2026-11-jingbean-core
  conclusion: 抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列表(费项类型/金额/uuid)，费项金额非正不参与拆分，无费项的SKU跳过费项拆分仍返回SKU级结果，拆分结果每个SKU金额带费项明细清单；涉及费项口径(如券/豆混抵、价格分摊)的PRD必须写清费项拆分边…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 抵扣拆分支持费项维度三级拆分，费项口径PRD需写清边界

## 定义
抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列表(费项类型/金额/uuid)，费项金额非正不参与拆分，无费项的SKU跳过费项拆分仍返回SKU级结果，拆分结果每个SKU金额带费项明细清单；涉及费项口径(如券/豆混抵、价格分摊)的PRD必须写清费项拆分边…

## 结构
- [jingbean-core-R021] `BeanDeductionRuleBaseService.splitBeanToSingleSku`：抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列表(费项类型/金额/uuid)，费项金额非正不参与拆分，无费项的SKU跳过费项拆分仍返回SKU级结果，拆分结果每个SKU金额带费项明细清单；涉及费项口径(如券/豆混抵、价格分摊)的PRD必须写清费项拆分边界(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core` |
