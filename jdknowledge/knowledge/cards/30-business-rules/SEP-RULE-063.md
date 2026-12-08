---
schema_version: 1
id: SEP-RULE-063
type: business-rule
title: jd-sep · common-risks · 易错点
domain: sep
tags:
- common-risks
- 易错点
- sep
- jd-sep:common-risks#易错点
summary: 易错点 - ShopHandlerUtilService.checkBusinessCancelNotRollbackStock ：取消不退库存是业务组能力，漏写会造成库存错回。 - ExchangeWareHandler.checkSwitchRule
  ：新老链路分流错误会导致同一需求落错系统。 - SepShop…
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - ShopHandlerUtilService.checkBusinessCancelNotRollbackStock ：取消不退库存是业务组能力，漏写会造成库存错回。 - ExchangeWareHandler.checkSwitchRule
    ：新老链路分流错误会导致同一需求落错系统。 - SepShop…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · common-risks · 易错点

## 定义
易错点 - ShopHandlerUtilService.checkBusinessCancelNotRollbackStock ：取消不退库存是业务组能力，漏写会造成库存错回。 - ExchangeWareHandler.checkSwitchRule ：新老链路分流错误会导致同一需求落错系统。 - SepShop…

## 结构
#### 易错点

- `ShopHandlerUtilService.checkBusinessCancelNotRollbackStock`：取消不退库存是业务组能力，漏写会造成库存错回。
- `ExchangeWareHandler.checkSwitchRule`：新老链路分流错误会导致同一需求落错系统。
- `SepShopExchangeServiceImpl.queryErpOrderDetail`：物流信息修改/查询依赖 ERP 订单详情，不能只看商城订单。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/common-risks.md#易错点` |
