---
schema_version: 1
id: SEP-RULE-027
type: business-rule
title: B-NA-03 增加多审批部门、到期日、有效/注销/离职状态及批量…
domain: finance
tags:
- B-NA-03
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 增加多审批部门、到期日、有效/注销/离职状态及批量导入；部门变化同步增删申请人关联，失效审批人不作为有效路由。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L122-L122
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L141-L141
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-03
  repo: newadmin.jpos
  commit:
  - acf783ad1
  - 783b301f
  - 5cc37655
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 增加多审批部门、到期日、有效/注销/离职状态及批量导入；部门变化同步增删申请人关联，失效审批人不作为有效路由。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-03
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:316-380
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:387-423
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/risk/impl/RiskServiceImpl.java:58-96
gaps:
- 动作
---

# B-NA-03 增加多审批部门、到期日、有效/注销/离职状态及批量…

## 定义
增加多审批部门、到期日、有效/注销/离职状态及批量导入；部门变化同步增删申请人关联，失效审批人不作为有效路由。

## 结构
增加多审批部门、到期日、有效/注销/离职状态及批量导入；部门变化同步增删申请人关联，失效审批人不作为有效路由。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L122-L122` |
