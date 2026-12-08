---
schema_version: 1
id: MALL-RULE-025
type: business-rule
title: 生活服务包非优惠券走风控专用通道plusPointTransact…
domain: mall
tags:
- 生活服务包非优惠券走风控专用通道plusPointTransaction
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: 生活服务包业务组（DUCC 配置，默认7007）且兑换非优惠券商品时，风控查询走专用通道 plusPointTransaction，其余场景走 simple activity 通道；调整生活服务包业务组配置时需同步维护各权益的风控业务组白名单
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R021
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_last_verified
  code_anchor: RiskServiceGatewayImpl.queryStrategy
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 生活服务包业务组（DUCC 配置，默认7007）且兑换非优惠券商品时，风控查询走专用通道 plusPointTransaction，其余场景走 simple activity 通道；调整生活服务包业务组配置时需同步维护各权益的风控业务组白名单
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 生活服务包非优惠券走风控专用通道plusPointTransact…

## 定义
生活服务包业务组（DUCC 配置，默认7007）且兑换非优惠券商品时，风控查询走专用通道 plusPointTransaction，其余场景走 simple activity 通道；调整生活服务包业务组配置时需同步维护各权益的风控业务组白名单

## 结构
- [fin-point-mall-R021] `RiskServiceGatewayImpl.queryStrategy`：生活服务包业务组（DUCC 配置，默认7007）且兑换非优惠券商品时，风控查询走专用通道 plusPointTransaction，其余场景走 simple_activity 通道；调整生活服务包业务组配置时需同步维护各权益的风控业务组白名单(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
