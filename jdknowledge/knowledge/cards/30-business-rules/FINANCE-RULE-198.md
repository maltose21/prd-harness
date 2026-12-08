---
schema_version: 1
id: FINANCE-RULE-198
type: business-rule
title: 运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页…
domain: finance
tags:
- 运营平台鉴权治理需要按授权key查询豆池权限
- 活动权限不应只依赖页面入口控制
- 预算
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页面入口控制
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R011
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanJsfServiceImpl.getAuthorityByKey
  source: TRD-批次4
  repo: newadmin.jpos
  rule_type: rule
  trigger: TRD-批次4-newadmin.jpos
  conclusion: 运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页面入口控制
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页…

## 定义
运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页面入口控制

## 结构
- [newadmin.jpos-R011] `JingBeanJsfServiceImpl.getAuthorityByKey`：运营平台鉴权治理需要按授权key查询豆池权限，活动权限不应只依赖页面入口控制(来源:TRD-2025-Q1-24-运营平台鉴权工单,代码已验证JingBeanJsfServiceImpl.getAuthorityByKey,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#TRD-批次4-newadmin.jpos` |
