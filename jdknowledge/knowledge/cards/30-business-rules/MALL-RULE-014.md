---
schema_version: 1
id: MALL-RULE-014
type: business-rule
title: 手机号-手机号模式下必须校验ExchangeApiParam.us…
domain: mall
tags:
- 手机号-手机号模式下必须校验ExchangeApiParam.userPhone
- 订单完成后把手机号写入物流表并传给plus异业发放接口
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 手机号-手机号模式下必须校验 ExchangeApiParam.userPhone ，订单完成后把手机号写入物流表并传给plus异业发放接口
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
  legacy_id: fin-point-mall-R011
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderCommandApiImpl.submitExchange
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 手机号-手机号模式下必须校验 ExchangeApiParam.userPhone ，订单完成后把手机号写入物流表并传给plus异业发放接口
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 手机号-手机号模式下必须校验ExchangeApiParam.us…

## 定义
手机号-手机号模式下必须校验 ExchangeApiParam.userPhone ，订单完成后把手机号写入物流表并传给plus异业发放接口

## 结构
- [fin-point-mall-R011] `ExchangeOrderCommandApiImpl.submitExchange`:手机号-手机号模式下必须校验`ExchangeApiParam.userPhone`，订单完成后把手机号写入物流表并传给plus异业发放接口(来源:TRD-2026-H2-15-异业手机号模式,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
