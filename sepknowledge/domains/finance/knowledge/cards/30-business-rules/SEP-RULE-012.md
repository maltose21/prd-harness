---
schema_version: 1
id: SEP-RULE-012
type: business-rule
title: B-FIN-03 DongJob 按调度分片扫描，只扫 cance…
domain: finance
tags:
- B-FIN-03
- fin-point-mall
- business-rule
- 代码同步
- finance
summary: DongJob 按调度分片扫描，只扫 cancel_exchange，重试次数严格大于配置才恢复；阈值走 DUCC，缺重试配置时不选事务。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L335-L335
- applications/exchange/knowledge/common-risks.md#L40-L40
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-FIN-03
  repo: fin-point-mall
  commit:
  - 60af12825
  - 99eb42714
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: DongJob 按调度分片扫描，只扫 cancel_exchange，重试次数严格大于配置才恢复；阈值走 DUCC，缺重试配置时不选事务。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-FIN-03
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fin-point-mall/fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/job/ExceptionExchangeOrderSagaAutoRecoveryJob.java:20-41
- fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:184-227
- fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:694-710
gaps:
- 动作
---

# B-FIN-03 DongJob 按调度分片扫描，只扫 cance…

## 定义
DongJob 按调度分片扫描，只扫 cancel_exchange，重试次数严格大于配置才恢复；阈值走 DUCC，缺重试配置时不选事务。

## 结构
DongJob 按调度分片扫描，只扫 cancel_exchange，重试次数严格大于配置才恢复；阈值走 DUCC，缺重试配置时不选事务。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L335-L335` |
