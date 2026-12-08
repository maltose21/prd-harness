---
schema_version: 1
id: SEP-RULE-039
type: business-rule
title: B-NS-04 审批通过先调 jingbean_erp 只改豆池结…
domain: finance
tags:
- B-NS-04
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 审批通过先调 jingbean_erp 只改豆池结束时间，再同事务更新规则和活动结束时间；ERP 失败抛出供 MQ 重试，活动更新带审批中 CAS。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L146-L146
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-04
  repo: newsoa.jpos
  commit:
  - 2313a246
  - 5bb2cd5f
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 审批通过先调 jingbean_erp 只改豆池结束时间，再同事务更新规则和活动结束时间；ERP 失败抛出供 MQ 重试，活动更新带审批中 CAS。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-04
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:68-165
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:174-200
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:217-240
gaps:
- 动作
---

# B-NS-04 审批通过先调 jingbean_erp 只改豆池结…

## 定义
审批通过先调 jingbean_erp 只改豆池结束时间，再同事务更新规则和活动结束时间；ERP 失败抛出供 MQ 重试，活动更新带审批中 CAS。

## 结构
审批通过先调 jingbean_erp 只改豆池结束时间，再同事务更新规则和活动结束时间；ERP 失败抛出供 MQ 重试，活动更新带审批中 CAS。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L146-L146` |
