---
schema_version: 1
id: MALL-RULE-017
type: business-rule
title: 老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留…
domain: mall
tags:
- 老TRD中的兑换接口库存验资仍落在提交兑换JSF入口
- 调用链需保留300ms库存状态依赖和不降级库存校验策略
- plus
- PLUS会员
- 资产侧
- 京豆通
- 积分洗京豆
- 资产洗豆
summary: 老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留300ms库存状态依赖和不降级库存校验策略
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
  legacy_id: fin-point-mall-R014
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 27
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderCommandApi.submitExchange
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留300ms库存状态依赖和不降级库存校验策略
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留…

## 定义
老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留300ms库存状态依赖和不降级库存校验策略

## 结构
- [fin-point-mall-R014] `ExchangeOrderCommandApi.submitExchange`:老TRD中的兑换接口库存验资仍落在提交兑换JSF入口，调用链需保留300ms库存状态依赖和不降级库存校验策略(来源:TRD-2025-Q3-17-库存验资上线,代码已验证ExchangeOrderCommandApi.submitExchange,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
