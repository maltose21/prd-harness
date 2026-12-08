---
schema_version: 1
id: FINANCE-RULE-213
type: business-rule
title: 权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人…
domain: finance
tags:
- 权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池
- 转移文件校验活动归属/名称/重复活动及接收人有效权限
- 接收人不能是原申请人；审批人仅支持注销。
- 预算
- 成本
- ERP
- 额度
- 豆池额度
summary: 权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池，转移文件校验活动归属/名称/重复活动及接收人有效权限，接收人不能是原申请人；审批人仅支持注销。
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
  legacy_id: newadmin.jpos-R024
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池，转移文件校验活动归属/名称/重复活动及接收人有效权限，接收人不能是原申请人；审批人仅支持注销。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人…

## 定义
权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池，转移文件校验活动归属/名称/重复活动及接收人有效权限，接收人不能是原申请人；审批人仅支持注销。

## 结构
- [newadmin.jpos-R024] `ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel`：权限注销要求已有记录、存在到期日且尚未到期、同类注销无在途；申请人可仅注销或注销并转移豆池，转移文件校验活动归属/名称/重复活动及接收人有效权限，接收人不能是原申请人；审批人仅支持注销。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:427#ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:438#ActivityRiskApprovalServiceImpl.revokeActivityRiskApprover,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |
