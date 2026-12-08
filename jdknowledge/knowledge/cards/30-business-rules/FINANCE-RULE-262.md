---
schema_version: 1
id: FINANCE-RULE-262
type: business-rule
title: 过期或关闭的回收计划会被清算，回收需求要区分计划状态
domain: finance
tags:
- 过期或关闭的回收计划会被清算
- 回收需求要区分计划状态
- POP商家
- 商家京豆
- 发放计划
- 商家账户
- 充值
- 商家豆
summary: 过期或关闭的回收计划会被清算，回收需求要区分计划状态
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
  legacy_id: pop-bean-R005
  legacy_type: rule
  legacy_path: applications/pop-bean/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: BeanRecoverTaskJob.clearBeanRecoverPlan
  source: code
  repo: pop-bean
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 过期或关闭的回收计划会被清算，回收需求要区分计划状态
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期或关闭的回收计划会被清算，回收需求要区分计划状态

## 定义
过期或关闭的回收计划会被清算，回收需求要区分计划状态

## 结构
- [pop-bean-R005] `BeanRecoverTaskJob.clearBeanRecoverPlan`：过期或关闭的回收计划会被清算，回收需求要区分计划状态(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/business-rules.md#业务规则要点` |
