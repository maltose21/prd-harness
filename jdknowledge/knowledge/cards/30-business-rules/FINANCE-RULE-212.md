---
schema_version: 1
id: FINANCE-RULE-212
type: business-rule
title: 活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即…
domain: finance
tags:
- 活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期
- 未到期续期、已到期按重新申请。
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期，未到期续期、已到期按重新申请。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R023
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityRiskApplicantServiceImpl.submitActivityApplicant
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期，未到期续期、已到期按重新申请。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即…

## 定义
活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期，未到期续期、已到期按重新申请。

## 结构
- [newadmin.jpos-R023] `ActivityRiskApplicantServiceImpl.submitActivityApplicant`：活动申请人与风控审批人权限申请支持首次/续期：有其他权限申请在途即拒；已有效拥有另一角色即互斥拒绝；仅到期前一个月内可续期，未到期续期、已到期按重新申请。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:381#ActivityRiskApplicantServiceImpl.submitActivityApplicant；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:387#ActivityRiskApprovalServiceImpl.submitActivityRiskApprover,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |
