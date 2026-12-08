---
schema_version: 1
id: SEP-RULE-026
type: business-rule
title: B-NA-02 申请人可仅注销或注销并转移豆池，审批人仅注销；校验…
domain: finance
tags:
- B-NA-02
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 申请人可仅注销或注销并转移豆池，审批人仅注销；校验活动归属/名称、接收人非原申请人且有有效申请人权限；在途注销或已过期拒绝。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L119-L119
- domains/finance/knowledge/architecture/code-context/jifen-soa.md#L194-L194
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-02
  repo: newadmin.jpos
  commit:
  - 52cca59c1
  - 35395cd7
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 申请人可仅注销或注销并转移豆池，审批人仅注销；校验活动归属/名称、接收人非原申请人且有有效申请人权限；在途注销或已过期拒绝。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:418-500
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:503-583
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:439-472
gaps:
- 动作
---

# B-NA-02 申请人可仅注销或注销并转移豆池，审批人仅注销；校验…

## 定义
申请人可仅注销或注销并转移豆池，审批人仅注销；校验活动归属/名称、接收人非原申请人且有有效申请人权限；在途注销或已过期拒绝。

## 结构
申请人可仅注销或注销并转移豆池，审批人仅注销；校验活动归属/名称、接收人非原申请人且有有效申请人权限；在途注销或已过期拒绝。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L119-L119` |
