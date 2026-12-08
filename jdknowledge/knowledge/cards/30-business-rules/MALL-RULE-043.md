---
schema_version: 1
id: MALL-RULE-043
type: business-rule
title: fin-point-mall · common-risks · 易…
domain: mall
tags:
- common-risks
- 易错点
- mall
- fin-point-mall:common-risks#易错点
summary: 易错点 - ExchangeOrderQueryDomainService.checkUserCanCancelMixPay ：混合支付取消条件多，漏掉积分/支付任一状态都会错判。 - SyncExchangeOrderLimitController.syncOldActivityWare
  ：老活动商品同步需要区分新…
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:common-risks#易错点
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - ExchangeOrderQueryDomainService.checkUserCanCancelMixPay ：混合支付取消条件多，漏掉积分/支付任一状态都会错判。 - SyncExchangeOrderLimitController.syncOldActivityWare
    ：老活动商品同步需要区分新…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · common-risks · 易…

## 定义
易错点 - ExchangeOrderQueryDomainService.checkUserCanCancelMixPay ：混合支付取消条件多，漏掉积分/支付任一状态都会错判。 - SyncExchangeOrderLimitController.syncOldActivityWare ：老活动商品同步需要区分新…

## 结构
#### 易错点

- `ExchangeOrderQueryDomainService.checkUserCanCancelMixPay`：混合支付取消条件多，漏掉积分/支付任一状态都会错判。
- `SyncExchangeOrderLimitController.syncOldActivityWare`：老活动商品同步需要区分新旧数据源。
- `CurrentLimitingCheckHandler.doCheck`：兑换链路有限流检查，高峰需求需写降级/提示。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/common-risks.md#易错点` |
