---
schema_version: 1
id: JOBS-RULE-002
type: business-rule
title: 过期数据计算和扣除是工具动作，执行前必须明确批次和范围
domain: jobs
tags:
- 过期数据计算和扣除是工具动作
- 执行前必须明确批次和范围
- 余额
- 台账
- 明细
- 流水
- 查询
- expire
summary: 过期数据计算和扣除是工具动作，执行前必须明确批次和范围
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount-R001
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasAction.deductExpireData
  source: code
  repo: jbeanAccount
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 过期数据计算和扣除是工具动作，执行前必须明确批次和范围
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期数据计算和扣除是工具动作，执行前必须明确批次和范围

## 定义
过期数据计算和扣除是工具动作，执行前必须明确批次和范围

## 结构
- [jbeanAccount-R001] `ExpireJpeasAction.deductExpireData`：过期数据计算和扣除是工具动作，执行前必须明确批次和范围(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#业务规则要点` |
