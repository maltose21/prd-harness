---
schema_version: 1
id: MALL-RULE-052
type: business-rule
title: 异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描…
domain: mall
tags:
- 异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL_EXCHANGE
- 重试次数须严格大于 DUCC retryCount
- 配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/events.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R035
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/events.md
  legacy_line: 28
  legacy_end_line: 28
  last_verified_basis: legacy_last_verified
  code_anchor: ExceptionExchangeOrderSagaAutoRecoveryJob.execute
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: 异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600
    分钟（以代码值为准）。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描…

## 定义
异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。

## 结构
- [fin-point-mall-R035] `ExceptionExchangeOrderSagaAutoRecoveryJob.execute`：异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL_EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/job/ExceptionExchangeOrderSagaAutoRecoveryJob.java:33#ExceptionExchangeOrderSagaAutoRecoveryJob.execute；fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:193#ExchangeOrderRecoveryDomainService.handleDbGroups；fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:694#DuccGatewayImpl.isRetryCountOver/getStuckDuration,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/events.md#代码同步2026-12-08-fin-point-mall` |
