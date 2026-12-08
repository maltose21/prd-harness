---
schema_version: 1
id: SEP-RULE-040
type: business-rule
title: B-NS-05 新增屏蔽用豆/退豆状态和轨迹日志更新，事务内校验批…
domain: finance
tags:
- B-NS-05
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 新增屏蔽用豆/退豆状态和轨迹日志更新，事务内校验批量行数；本增量只形成审批留痕，不形成实际拦截执行。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L149-L149
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-05
  repo: newsoa.jpos
  commit:
  - '13306121'
  - 7a60a745
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增屏蔽用豆/退豆状态和轨迹日志更新，事务内校验批量行数；本增量只形成审批留痕，不形成实际拦截执行。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-05
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ShieldApprovalAuditStatusUpdateImpl.java:50-107
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/trace/impl/ShieldApprovalLogTraceImpl.java:54-103
gaps:
- 动作
---

# B-NS-05 新增屏蔽用豆/退豆状态和轨迹日志更新，事务内校验批…

## 定义
新增屏蔽用豆/退豆状态和轨迹日志更新，事务内校验批量行数；本增量只形成审批留痕，不形成实际拦截执行。

## 结构
新增屏蔽用豆/退豆状态和轨迹日志更新，事务内校验批量行数；本增量只形成审批留痕，不形成实际拦截执行。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L149-L149` |
