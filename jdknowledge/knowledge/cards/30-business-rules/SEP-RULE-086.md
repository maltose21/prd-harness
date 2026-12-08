---
schema_version: 1
id: SEP-RULE-086
type: business-rule
title: TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，…
domain: sep
tags:
- TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口
- color网关接口使用网关pi
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，color网关接口使用网关pin，非color接口替换新JSF登录态校验
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R011
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: '[无代码锚点,业务规则]'
  source: TRD-批次4
  repo: jposMiddleware
  rule_type: rule
  trigger: TRD-批次4-jposMiddleware
  conclusion: TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，color网关接口使用网关pin，非color接口替换新JSF登录态校验
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，…

## 定义
TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，color网关接口使用网关pin，非color接口替换新JSF登录态校验

## 结构
- [jposMiddleware-R011] TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，color网关接口使用网关pin，非color接口替换新JSF登录态校验(来源:TRD-2026-H1-6-加油站登录态验签,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware` |
