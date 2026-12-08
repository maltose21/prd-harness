---
schema_version: 1
id: JOBS-RULE-103
type: business-rule
title: 原监听器已重构为 ActivityAuditStatusInsta…
domain: jobs
tags:
- 原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl
- 并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原 FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 JoySkyUtil。
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl，并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原
  FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 Joy…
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
  legacy_id: newsoa.jpos-R016
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 32
  legacy_end_line: 32
  last_verified_basis: legacy_last_verified
  code_anchor: JoySkyApprovalProcessListener.handleMsg
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl，并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原
    FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 Joy…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 原监听器已重构为 ActivityAuditStatusInsta…

## 定义
原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl，并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原 FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 Joy…

## 结构
- [newsoa.jpos-R016] `JoySkyApprovalProcessListener.handleMsg`：原监听器已重构为 ActivityAuditStatusInstanceUpdateImpl，并由 JoySkyApprovalProcessListener 统一分发活动、申请人、风控审批人、权限注销、豆池延期、用豆/返豆屏蔽六类处理；原 FINISH/ROLLBACK/END/CANCEL 映射逻辑迁移到 JoySkyUtil。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/JoySkyApprovalProcessListener.java:60#JoySkyApprovalProcessListener.handleMsg；newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/utils/JoySkyUtil.java:53#JoySkyUtil.convertToActivityAuditStatus,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
