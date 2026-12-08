---
schema_version: 1
id: FINANCE-RULE-188
type: business-rule
title: 过期规则可查询，过期策略需求应先复用现有规则
domain: finance
tags:
- 过期规则可查询
- 过期策略需求应先复用现有规则
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 过期规则可查询，过期策略需求应先复用现有规则
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R003
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: ExpiredRulesService.queryExpiredRules
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 过期规则可查询，过期策略需求应先复用现有规则
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期规则可查询，过期策略需求应先复用现有规则

## 定义
过期规则可查询，过期策略需求应先复用现有规则

## 结构
- [newadmin.jpos-R003] `ExpiredRulesService.queryExpiredRules`：过期规则可查询，过期策略需求应先复用现有规则(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#业务规则要点` |
