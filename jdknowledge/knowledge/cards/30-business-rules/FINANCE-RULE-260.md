---
schema_version: 1
id: FINANCE-RULE-260
type: business-rule
title: 商家京豆消耗按日统计，报表口径不是实时流水总和
domain: finance
tags:
- 商家京豆消耗按日统计
- 报表口径不是实时流水总和
- POP商家
- 发放计划
- 商家账户
- 回收
- 充值
- 商家豆
summary: 商家京豆消耗按日统计，报表口径不是实时流水总和
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-R003
  legacy_type: rule
  legacy_path: applications/pop-bean/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: BeanTaskJob.saveBeanDaily
  source: code
  repo: pop-bean
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 商家京豆消耗按日统计，报表口径不是实时流水总和
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商家京豆消耗按日统计，报表口径不是实时流水总和

## 定义
商家京豆消耗按日统计，报表口径不是实时流水总和

## 结构
- [pop-bean-R003] `BeanTaskJob.saveBeanDaily`：商家京豆消耗按日统计，报表口径不是实时流水总和(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/business-rules.md#业务规则要点` |
