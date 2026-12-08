---
schema_version: 1
id: FINANCE-RULE-210
type: business-rule
title: 接口活动提交tokenKey防重，重复提交返回失败
domain: finance
tags:
- 接口活动提交tokenKey防重
- 重复提交返回失败
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 接口活动提交通过tokenKey在Jimdb自增防重——同一tokenKey的重复提交直接返回"重复请求"失败，tokenKey由页面进入时生成（tokenKeyValue）随表单提交；PRD中活动提交类需求需写明防重口径与重复提交提示
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R022
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  code_anchor: InterfaceActivityActionApi.submitActivity
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 接口活动提交通过tokenKey在Jimdb自增防重——同一tokenKey的重复提交直接返回"重复请求"失败，tokenKey由页面进入时生成（tokenKeyValue）随表单提交；PRD中活动提交类需求需写明防重口径与重复提交提示
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 接口活动提交tokenKey防重，重复提交返回失败

## 定义
接口活动提交通过tokenKey在Jimdb自增防重——同一tokenKey的重复提交直接返回"重复请求"失败，tokenKey由页面进入时生成（tokenKeyValue）随表单提交；PRD中活动提交类需求需写明防重口径与重复提交提示

## 结构
- [newadmin.jpos-R022] `InterfaceActivityActionApi.submitActivity`：接口活动提交通过tokenKey在Jimdb自增防重——同一tokenKey的重复提交直接返回"重复请求"失败，tokenKey由页面进入时生成（tokenKeyValue）随表单提交；PRD中活动提交类需求需写明防重口径与重复提交提示(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
