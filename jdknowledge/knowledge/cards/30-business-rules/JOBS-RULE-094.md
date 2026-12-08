---
schema_version: 1
id: JOBS-RULE-094
type: business-rule
title: 活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限…
domain: jobs
tags:
- 活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入
- 续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系
- 审批人按新旧部门差集同步申请人关系。
- 定时任务
- job
- 补偿
- 回刷
- 重刷
summary: 活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系，审批人按新旧部门差集同步申请人关系。
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R017
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系，审批人按新旧部门差集同步申请人关系。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限…

## 定义
活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系，审批人按新旧部门差集同步申请人关系。

## 结构
- [newsoa.jpos-R017] `ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage`：活动申请人/风控审批人仅在 JoySky 审批通过时创建或更新权限：首次插入，续期更新；到期由 applicantRenewalShortTermSwitch 决定测试 1 天或正常 12 个月；申请人重算部门风控关系，审批人按新旧部门差集同步申请人关系。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityApplicantAuditStatusUpdateImpl.java:166#ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityRiskApprovalAuditStatusUpdateImpl.java:190#ActivityRiskApprovalAuditStatusUpdateImpl.getActivityRiskApprovalManage,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
