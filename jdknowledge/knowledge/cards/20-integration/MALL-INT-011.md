---
schema_version: 1
id: MALL-INT-011
type: integration
title: fin-point-mall · events · 代码同步202…
domain: mall
tags:
- events
- 代码同步2026-12-08-fin-point-mall
- mall
- fin-point-mall:events#代码同步2026-12-08-fin-point-mall
summary: '[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R035] ExceptionExchangeOrderSagaAutoRecoveryJob.execute ：异常兑换单自动恢复
  Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL EXCHANGE，重试…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/events.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:events#代码同步2026-12-08-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/events.md
  legacy_line: 26
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  upstream: fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · events · 代码同步202…

## 定义
[代码同步2026-12-08-fin-point-mall] - [fin-point-mall-R035] ExceptionExchangeOrderSagaAutoRecoveryJob.execute ：异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL EXCHANGE，重试…

## 结构
#### [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R035] `ExceptionExchangeOrderSagaAutoRecoveryJob.execute`：异常兑换单自动恢复 Job 按任务分片调用动态分库恢复；批量只扫描 CANCEL_EXCHANGE，重试次数须严格大于 DUCC retryCount，配置缺失时不按次数纳入；stuckDuration 缺省返回 3600 分钟（以代码值为准）。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/job/ExceptionExchangeOrderSagaAutoRecoveryJob.java:33#ExceptionExchangeOrderSagaAutoRecoveryJob.execute；fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:193#ExchangeOrderRecoveryDomainService.handleDbGroups；fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:694#DuccGatewayImpl.isRetryCountOver/getStuckDuration,last_verified:2026-12-08)。
- [fin-point-mall-R040] `TransactionRepositoryImpl.findRetryNodeByTxId`：恢复所用当前重试节点不再靠固定推断：先由 txId 查主事务，再用 saga_execute_plan 当前索引关联 saga_action_record 获取 actionName；终态或缺记录时返回空并跳过恢复。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/transaction/repository/impl/TransactionRepositoryImpl.java:109#TransactionRepositoryImpl.findRetryNodeByTxId,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/events.md#代码同步2026-12-08-fin-point-mall` |
