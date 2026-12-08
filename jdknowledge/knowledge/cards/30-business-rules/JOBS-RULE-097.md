---
schema_version: 1
id: JOBS-RULE-097
type: business-rule
title: 豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新…
domain: jobs
tags:
- 豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间
- 失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间
- 活动更新带 audit_status=0 CAS；非通过只更新活动审批状态。
- 定时任务
- job
- 补偿
- 回刷
- 重刷
summary: 豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间，失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间，活动更新带 audit status=0 CAS；非通过只更新活动审批状态。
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
  legacy_id: newsoa.jpos-R020
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 26
  legacy_end_line: 26
  last_verified_basis: legacy_last_verified
  code_anchor: DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间，失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间，活动更新带 audit status=0 CAS；非通过只更新活动审批状态。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新…

## 定义
豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间，失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间，活动更新带 audit status=0 CAS；非通过只更新活动审批状态。

## 结构
- [newsoa.jpos-R020] `DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus`：豆池延期审批通过后先清活动规则缓存并向财务业务账户写原开始时间+新结束时间，失败抛异常交 MQ；随后同事务更新活动规则与活动结束时间，活动更新带 audit_status=0 CAS；非通过只更新活动审批状态。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:119#DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus；newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/exchange/ActivityMapper.xml:796#ActivityMapper.updateActivityTime,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
