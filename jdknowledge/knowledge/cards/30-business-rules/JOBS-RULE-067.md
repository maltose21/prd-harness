---
schema_version: 1
id: JOBS-RULE-067
type: business-rule
title: newsoa.jpos · business-rules · 业务…
domain: jobs
tags:
- business-rules
- 业务规则要点
- jobs
- newsoa.jpos:business-rules#业务规则要点
summary: 业务规则要点 - [newsoa.jpos-R001] JingBeanRpcManagerServiceImpl.deduct ：扣除京豆由 SOA 服务处理，调用方需区分扣除和发放(last verified:2026-11-02)。
  - [newsoa.jpos-R002] JingBeanRpcManager…
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newsoa.jpos
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [newsoa.jpos-R001] JingBeanRpcManagerServiceImpl.deduct ：扣除京豆由 SOA 服务处理，调用方需区分扣除和发放(last verified:2026-11-02)。
    - [newsoa.jpos-R002] JingBeanRpcManager…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · business-rules · 业务…

## 定义
业务规则要点 - [newsoa.jpos-R001] JingBeanRpcManagerServiceImpl.deduct ：扣除京豆由 SOA 服务处理，调用方需区分扣除和发放(last verified:2026-11-02)。 - [newsoa.jpos-R002] JingBeanRpcManager…

## 结构
#### 业务规则要点

- [newsoa.jpos-R001] `JingBeanRpcManagerServiceImpl.deduct`：扣除京豆由 SOA 服务处理，调用方需区分扣除和发放(last_verified:2026-11-02)。
- [newsoa.jpos-R002] `JingBeanRpcManagerServiceImpl.enforceConsume`：强制消费有独立方法，权限和适用场景需单列(last_verified:2026-11-02)。
- [newsoa.jpos-R003] `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚走独立方法，逆向必须关联原交易(last_verified:2026-11-02)。
- [newsoa.jpos-R004] `JingBeanExpireQueryRpcServiceImpl.queryExpirePoints`：过期豆查询覆盖营销豆和普通豆(last_verified:2026-11-02)。
- [newsoa.jpos-R005] `JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints`：普通豆过期数有单独查询，合并展示要说明口径(last_verified:2026-11-02)。
- [newsoa.jpos-R006] `JpeasTaskServiceBaseService.ruleFilter`：任务执行前会按规则过滤，批处理需求不能假设所有任务都会执行(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#业务规则要点` |
