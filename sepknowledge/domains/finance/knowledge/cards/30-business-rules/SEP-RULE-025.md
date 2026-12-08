---
schema_version: 1
id: SEP-RULE-025
type: business-rule
title: B-NA-01 新增 JoySky 申请/续期；有未完成权限申请即…
domain: finance
tags:
- B-NA-01
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 新增 JoySky 申请/续期；有未完成权限申请即拒绝，申请人与审批人有效身份互斥，仅到期前一个月可续期，过期后按重新申请。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L116-L116
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-01
  repo: newadmin.jpos
  commit:
  - 22868e258
  - ab1609436
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增 JoySky 申请/续期；有未完成权限申请即拒绝，申请人与审批人有效身份互斥，仅到期前一个月可续期，过期后按重新申请。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:381-414
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:387-423
- newadmin.jpos/jpos-admin-common/src/main/java/com/jd/jpos/admin/common/constant/JoySkyConstants.java:24
- newadmin.jpos/jpos-admin-common/src/main/java/com/jd/jpos/admin/common/constant/JoySkyConstants.java:40-46
gaps:
- 动作
---

# B-NA-01 新增 JoySky 申请/续期；有未完成权限申请即…

## 定义
新增 JoySky 申请/续期；有未完成权限申请即拒绝，申请人与审批人有效身份互斥，仅到期前一个月可续期，过期后按重新申请。

## 结构
新增 JoySky 申请/续期；有未完成权限申请即拒绝，申请人与审批人有效身份互斥，仅到期前一个月可续期，过期后按重新申请。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L116-L116` |
