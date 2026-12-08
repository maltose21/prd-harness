---
schema_version: 1
id: MALL-RULE-016
type: business-rule
title: ERP订单兑换校验库存状态时调用AreaStockStateExp…
domain: mall
tags:
- ERP订单兑换校验库存状态时调用AreaStockStateExport查询区域库存
- 无货应在兑换校验/兑换接口拦截
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: ERP订单兑换校验库存状态时调用 AreaStockStateExport 查询区域库存，无货应在兑换校验/兑换接口拦截
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R013
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 26
  legacy_end_line: 26
  last_verified_basis: legacy_last_verified
  code_anchor: AreaStockGatewayImpl.queryAreaStockStateGlobal
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: ERP订单兑换校验库存状态时调用 AreaStockStateExport 查询区域库存，无货应在兑换校验/兑换接口拦截
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# ERP订单兑换校验库存状态时调用AreaStockStateExp…

## 定义
ERP订单兑换校验库存状态时调用 AreaStockStateExport 查询区域库存，无货应在兑换校验/兑换接口拦截

## 结构
- [fin-point-mall-R013] `AreaStockGatewayImpl.queryAreaStockStateGlobal`:ERP订单兑换校验库存状态时调用`AreaStockStateExport`查询区域库存，无货应在兑换校验/兑换接口拦截(来源:TRD-2025-Q3-17-ERP订单校验库存,代码已验证AreaStockGatewayImpl.queryAreaStockStateGlobal,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
