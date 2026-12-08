---
schema_version: 1
id: MALL-RULE-001
type: business-rule
title: fin-point-mall · business-rules ·…
domain: mall
tags:
- business-rules
- 业务规则要点
- mall
- fin-point-mall:business-rules#业务规则要点
summary: 业务规则要点 - [fin-point-mall-R001] ExchangeOrderQueryDomainService.checkUserCanCancel ：用户端取消前会校验是否可取消(last verified:2026-11-02)。
  - [fin-point-mall-R002] ExchangeOr…
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [fin-point-mall-R001] ExchangeOrderQueryDomainService.checkUserCanCancel ：用户端取消前会校验是否可取消(last verified:2026-11-02)。
    - [fin-point-mall-R002] ExchangeOr…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · business-rules ·…

## 定义
业务规则要点 - [fin-point-mall-R001] ExchangeOrderQueryDomainService.checkUserCanCancel ：用户端取消前会校验是否可取消(last verified:2026-11-02)。 - [fin-point-mall-R002] ExchangeOr…

## 结构
#### 业务规则要点

- [fin-point-mall-R001] `ExchangeOrderQueryDomainService.checkUserCanCancel`：用户端取消前会校验是否可取消(last_verified:2026-11-02)。
- [fin-point-mall-R002] `ExchangeOrderQueryDomainService.checkUserCanCancelAuth`：取消还要校验用户授权(last_verified:2026-11-02)。
- [fin-point-mall-R003] `ExchangeOrderQueryDomainService.checkUserCanCancelMixPay`：混合支付取消需同时看商品类型、积分操作状态等条件(last_verified:2026-11-02)。
- [fin-point-mall-R004] `SyncExchangeOrderLimitController.syncActivity`：支持同步旧活动到新订单限制域(last_verified:2026-11-02)。
- [fin-point-mall-R005] `SyncExchangeOrderLimitController.syncActivityWare`：可按活动商品 ID 同步限制数据(last_verified:2026-11-02)。
- [fin-point-mall-R006] `QueryExchangeOrderLogListApiResult.of`：订单日志分页结果有统一构造，审计需求应走日志查询(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#业务规则要点` |
