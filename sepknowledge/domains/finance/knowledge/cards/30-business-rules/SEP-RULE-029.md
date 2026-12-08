---
schema_version: 1
id: SEP-RULE-029
type: business-rule
title: B-NA-05 总开关、业务类型双白名单、发放权限、活动灰度均满足…
domain: finance
tags:
- B-NA-05
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 总开关、业务类型双白名单、发放权限、活动灰度均满足才展示定向发豆，且进行中并非审批中才可用；命中活动可配置下线追加并由服务端拒绝。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L128-L128
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-05
  repo: newadmin.jpos
  commit:
  - c3ccb816
  - 883ca0fc
  - 9ffde462
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 总开关、业务类型双白名单、发放权限、活动灰度均满足才展示定向发豆，且进行中并非审批中才可用；命中活动可配置下线追加并由服务端拒绝。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-05
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/common/activity/ActivityHelper.java:59-164
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:1362-1408
gaps:
- 动作
---

# B-NA-05 总开关、业务类型双白名单、发放权限、活动灰度均满足…

## 定义
总开关、业务类型双白名单、发放权限、活动灰度均满足才展示定向发豆，且进行中并非审批中才可用；命中活动可配置下线追加并由服务端拒绝。

## 结构
总开关、业务类型双白名单、发放权限、活动灰度均满足才展示定向发豆，且进行中并非审批中才可用；命中活动可配置下线追加并由服务端拒绝。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L128-L128` |
