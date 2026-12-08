---
schema_version: 1
id: FINANCE-RULE-190
type: business-rule
title: 规则项按类型查询，地区/商品分类需要分开维护
domain: finance
tags:
- 规则项按类型查询
- 地区/商品分类需要分开维护
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 规则项按类型查询，地区/商品分类需要分开维护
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
  legacy_id: newadmin.jpos-R005
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityRulesItemsServiceImpl.queryItemsForType
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 规则项按类型查询，地区/商品分类需要分开维护
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 规则项按类型查询，地区/商品分类需要分开维护

## 定义
规则项按类型查询，地区/商品分类需要分开维护

## 结构
- [newadmin.jpos-R005] `ActivityRulesItemsServiceImpl.queryItemsForType`：规则项按类型查询，地区/商品分类需要分开维护(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#业务规则要点` |
