---
schema_version: 1
id: SEP-RULE-042
type: business-rule
title: B-NS-07 批次锁、主库复核、活动进行中和明细数一致后 CAS…
domain: finance
tags:
- B-NS-07
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 批次锁、主库复核、活动进行中和明细数一致后 CAS 待执行到执行中，再分页生成任务；trigger 定义每分钟但配置引用注释。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L155-L155
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-07
  repo: newsoa.jpos
  commit:
  - b03bc485
  - 287e4d69
  - bfd4bbf0
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 批次锁、主库复核、活动进行中和明细数一致后 CAS 待执行到执行中，再分页生成任务；trigger 定义每分钟但配置引用注释。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-07
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:62-145
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:150-219
- newsoa.jpos/jpos-soa-job/src/main/resources/spring/spring-config-job.xml:394-411
gaps:
- 动作
---

# B-NS-07 批次锁、主库复核、活动进行中和明细数一致后 CAS…

## 定义
批次锁、主库复核、活动进行中和明细数一致后 CAS 待执行到执行中，再分页生成任务；trigger 定义每分钟但配置引用注释。

## 结构
批次锁、主库复核、活动进行中和明细数一致后 CAS 待执行到执行中，再分页生成任务；trigger 定义每分钟但配置引用注释。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L155-L155` |
