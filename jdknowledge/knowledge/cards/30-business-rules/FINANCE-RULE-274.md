---
schema_version: 1
id: FINANCE-RULE-274
type: business-rule
title: pop-bean · data-model · 关键数据对象
domain: finance
tags:
- data-model
- 关键数据对象
- finance
- pop-bean:data-model#关键数据对象
summary: 关键数据对象 - BeanOperateRecordDO/BeanSendDetailDO：商家京豆操作与发放明细。 - BeanAccountDO：商家京豆账户。 - BeanSendMqDO/BeanSendMqVO：发豆消息对象。
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/data-model.md#关键数据对象
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean:data-model#关键数据对象
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/data-model.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean
  rule_type: section
  trigger: 关键数据对象
  conclusion: 关键数据对象 - BeanOperateRecordDO/BeanSendDetailDO：商家京豆操作与发放明细。 - BeanAccountDO：商家京豆账户。 - BeanSendMqDO/BeanSendMqVO：发豆消息对象。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · data-model · 关键数据对象

## 定义
关键数据对象 - BeanOperateRecordDO/BeanSendDetailDO：商家京豆操作与发放明细。 - BeanAccountDO：商家京豆账户。 - BeanSendMqDO/BeanSendMqVO：发豆消息对象。

## 结构
#### 关键数据对象

- BeanOperateRecordDO/BeanSendDetailDO：商家京豆操作与发放明细。
- BeanAccountDO：商家京豆账户。
- BeanSendMqDO/BeanSendMqVO：发豆消息对象。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/data-model.md#关键数据对象` |
