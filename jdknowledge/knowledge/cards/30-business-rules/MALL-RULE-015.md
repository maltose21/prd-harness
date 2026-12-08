---
schema_version: 1
id: MALL-RULE-015
type: business-rule
title: 京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑…
domain: mall
tags:
- 京豆通ERP、支付券、异业兑换需接入营销风控拦截
- 避免爆品和低价兑换绕过风控；范围已扩展至五类权益（见R019）
- plus
- PLUS会员
- 资产侧
- 验资
- 积分洗京豆
- 资产洗豆
summary: 京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑换绕过风控；风控范围已扩展至券包/寄件/健康问诊/读书/体检等五类权益，各权益独立降级开关与业务组白名单（见R019）
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R012
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderCommandApiImpl.submitExchange
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑换绕过风控；风控范围已扩展至券包/寄件/健康问诊/读书/体检等五类权益，各权益独立降级开关与业务组白名单（见R019）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑…

## 定义
京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑换绕过风控；风控范围已扩展至券包/寄件/健康问诊/读书/体检等五类权益，各权益独立降级开关与业务组白名单（见R019）

## 结构
- [fin-point-mall-R012] `ExchangeOrderCommandApiImpl.submitExchange`:京豆通ERP、支付券、异业兑换需接入营销风控拦截，避免爆品和低价兑换绕过风控；风控范围已扩展至券包/寄件/健康问诊/读书/体检等五类权益，各权益独立降级开关与业务组白名单（见R019）(来源:TRD-2026-H1-20-京豆通uat风控+代码同步2026-11,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
