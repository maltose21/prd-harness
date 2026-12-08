---
schema_version: 1
id: FINANCE-RULE-271
type: business-rule
title: pop-bean · common-risks · 易错点
domain: finance
tags:
- common-risks
- 易错点
- finance
- pop-bean:common-risks#易错点
summary: 易错点 - BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo ：活动风控字段缺失会影响商家京豆消费校验。 - BeanTaskJob.delExpireBeanDetailDB
  ：明细逻辑删除会影响历史报表和客诉追溯。 - BeanRecoverTas…
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean:common-risks#易错点
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo ：活动风控字段缺失会影响商家京豆消费校验。 - BeanTaskJob.delExpireBeanDetailDB
    ：明细逻辑删除会影响历史报表和客诉追溯。 - BeanRecoverTas…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · common-risks · 易错点

## 定义
易错点 - BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo ：活动风控字段缺失会影响商家京豆消费校验。 - BeanTaskJob.delExpireBeanDetailDB ：明细逻辑删除会影响历史报表和客诉追溯。 - BeanRecoverTas…

## 结构
#### 易错点

- `BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo`：活动风控字段缺失会影响商家京豆消费校验。
- `BeanTaskJob.delExpireBeanDetailDB`：明细逻辑删除会影响历史报表和客诉追溯。
- `BeanRecoverTaskJob.refreshPlanDaily`：重刷任务可能覆盖统计口径，需限定日期和计划范围。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/common-risks.md#易错点` |
