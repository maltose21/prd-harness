---
schema_version: 1
id: MALL-RULE-079
type: business-rule
title: 新架构订单日志/兑换记录查询需支持分页查询兑换记录
domain: mall
tags:
- 新架构订单日志/兑换记录查询需支持分页查询兑换记录
- 积分商城
- 通兑
- 库存
- 兑鸥
- 藏经阁
- 京豆商城
- 适配层
summary: 新架构订单日志/兑换记录查询需支持分页查询兑换记录
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/business-rules.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep-R011
  legacy_type: rule
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: ScoreExchangeProviderServiceImpl.queryScoreExchangeList
  source: TRD-批次1
  repo: point-shop-sep
  rule_type: rule
  trigger: TRD-批次1-point-shop-sep
  conclusion: 新架构订单日志/兑换记录查询需支持分页查询兑换记录
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新架构订单日志/兑换记录查询需支持分页查询兑换记录

## 定义
新架构订单日志/兑换记录查询需支持分页查询兑换记录

## 结构
- [point-shop-sep-R011] `ScoreExchangeProviderServiceImpl.queryScoreExchangeList`:新架构订单日志/兑换记录查询需支持分页查询兑换记录(来源:TRD-2025-Q3-7-新架构订单日志查询接口文档,代码已验证ScoreExchangeProviderServiceImpl.queryScoreExchangeList；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/business-rules.md#TRD-批次1-point-shop-sep` |
