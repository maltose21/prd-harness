---
schema_version: 1
id: MALL-RULE-040
type: business-rule
title: 通下下单库存域新增 canLocateQqdSite=0，覆盖所有…
domain: mall
tags:
- 通下下单库存域新增 canLocateQqdSite=0
- 覆盖所有业务组与订单类型
- 避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R037
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 54
  legacy_end_line: 54
  last_verified_basis: legacy_last_verified
  code_anchor: JdPassSubmitOrderGatewayImpl.addStockParam
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: 通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 通下下单库存域新增 canLocateQqdSite=0，覆盖所有…

## 定义
通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。

## 结构
- [fin-point-mall-R037] `JdPassSubmitOrderGatewayImpl.addStockParam`：通下下单库存域新增 canLocateQqdSite=0，覆盖所有业务组与订单类型，避免无门店信息的积分商城被定位为秒送；DUCC can.locate.qqd.site.enable 默认 true，关闭则不传该参数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:492#JdPassSubmitOrderGatewayImpl.addStockParam,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-12-08-fin-point-mall` |
