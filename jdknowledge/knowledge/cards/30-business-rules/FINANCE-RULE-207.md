---
schema_version: 1
id: FINANCE-RULE-207
type: business-rule
title: 京豆明细查询接入DUCC可配防刷限流，默认1秒1次，异常放行
domain: finance
tags:
- 京豆明细查询接入DUCC可配防刷限流
- 默认1秒1次
- 异常放行
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 京豆明细查询类接口（个人京豆明细/当前库/历史库三场景）接入防刷限流——按登录用户pin+场景在Jimdb滑动窗口计数，限流阈值与时间窗走DUCC配置，未配置时默认1秒1次；限流组件异常时放行不阻断查询，导出场景不限流；PRD中查询类需求需写明限流口径与触发提示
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
  legacy_id: newadmin.jpos-R019
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_last_verified
  code_anchor: RateLimitServiceImpl.verifyPinRateLimit
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 京豆明细查询类接口（个人京豆明细/当前库/历史库三场景）接入防刷限流——按登录用户pin+场景在Jimdb滑动窗口计数，限流阈值与时间窗走DUCC配置，未配置时默认1秒1次；限流组件异常时放行不阻断查询，导出场景不限流；PRD中查询类需求需写明限流口径与触发提示
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 京豆明细查询接入DUCC可配防刷限流，默认1秒1次，异常放行

## 定义
京豆明细查询类接口（个人京豆明细/当前库/历史库三场景）接入防刷限流——按登录用户pin+场景在Jimdb滑动窗口计数，限流阈值与时间窗走DUCC配置，未配置时默认1秒1次；限流组件异常时放行不阻断查询，导出场景不限流；PRD中查询类需求需写明限流口径与触发提示

## 结构
- [newadmin.jpos-R019] `RateLimitServiceImpl.verifyPinRateLimit`：京豆明细查询类接口（个人京豆明细/当前库/历史库三场景）接入防刷限流——按登录用户pin+场景在Jimdb滑动窗口计数，限流阈值与时间窗走DUCC配置，未配置时默认1秒1次；限流组件异常时放行不阻断查询，导出场景不限流；PRD中查询类需求需写明限流口径与触发提示(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
