---
schema_version: 1
id: MALL-RULE-024
type: business-rule
title: 兑换商品类型映射风控营销资源类型，未映射类型跳过风控放行
domain: mall
tags:
- 兑换商品类型映射风控营销资源类型
- 未映射类型跳过风控放行
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 兑换商品类型映射风控营销资源类型——优惠券=1、京东商品=4、科技券=5、PLUS异业=6、PLUS券包=7、京东寄件=8、京东健康问诊=9、京东读书=10、爱康国宾体检=11；未映射的新权益类型会走风控异常放行（本次跳过风控不拦截），新增权益类型接入兑换时必须同步补映射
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
  legacy_id: fin-point-mall-R020
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_last_verified
  code_anchor: RiskServiceGatewayImpl.findRsTypeByExchangeWareType
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 兑换商品类型映射风控营销资源类型——优惠券=1、京东商品=4、科技券=5、PLUS异业=6、PLUS券包=7、京东寄件=8、京东健康问诊=9、京东读书=10、爱康国宾体检=11；未映射的新权益类型会走风控异常放行（本次跳过风控不拦截），新增权益类型接入兑换时必须同步补映射
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换商品类型映射风控营销资源类型，未映射类型跳过风控放行

## 定义
兑换商品类型映射风控营销资源类型——优惠券=1、京东商品=4、科技券=5、PLUS异业=6、PLUS券包=7、京东寄件=8、京东健康问诊=9、京东读书=10、爱康国宾体检=11；未映射的新权益类型会走风控异常放行（本次跳过风控不拦截），新增权益类型接入兑换时必须同步补映射

## 结构
- [fin-point-mall-R020] `RiskServiceGatewayImpl.findRsTypeByExchangeWareType`：兑换商品类型映射风控营销资源类型——优惠券=1、京东商品=4、科技券=5、PLUS异业=6、PLUS券包=7、京东寄件=8、京东健康问诊=9、京东读书=10、爱康国宾体检=11；未映射的新权益类型会走风控异常放行（本次跳过风控不拦截），新增权益类型接入兑换时必须同步补映射(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
