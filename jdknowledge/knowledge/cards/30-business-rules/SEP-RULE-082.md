---
schema_version: 1
id: SEP-RULE-082
type: business-rule
title: 余额汇总查询通过BeanRequest<QueryUserBean…
domain: sep
tags:
- 余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam>入参承接pin等参数
- 异常分JingBeanException和通用异常记录
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: 余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam 入参承接pin等参数，异常分JingBeanException和通用异常记录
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
  legacy_id: jposMiddleware-R007
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: BeanQueryJsfFacadeImpl.queryUserBeanSummary
  source: TRD-批次4
  repo: jposMiddleware
  rule_type: rule
  trigger: TRD-批次4-jposMiddleware
  conclusion: 余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam 入参承接pin等参数，异常分JingBeanException和通用异常记录
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 余额汇总查询通过BeanRequest<QueryUserBean…

## 定义
余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam 入参承接pin等参数，异常分JingBeanException和通用异常记录

## 结构
- [jposMiddleware-R007] `BeanQueryJsfFacadeImpl.queryUserBeanSummary`：余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam>入参承接pin等参数，异常分JingBeanException和通用异常记录(来源:TRD-2025-Q3-余额汇总查询接口,代码已验证BeanQueryJsfFacadeImpl.queryUserBeanSummary,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware` |
