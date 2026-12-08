---
schema_version: 1
id: JOBS-RULE-100
type: business-rule
title: 失败明细重试成功通过 issue status=2→1 的 CAS…
domain: jobs
tags:
- 失败明细重试成功通过 issue_status=2→1 的 CAS 清失败原因并更新发生时间
- 随后重算批次成功/失败数
- 并仅对 status=3 已完成批次刷新冗余计数。
- 定时任务
- job
- 补偿
- 回刷
- 重刷
summary: 失败明细重试成功通过 issue status=2→1 的 CAS 清失败原因并更新发生时间，随后重算批次成功/失败数，并仅对 status=3 已完成批次刷新冗余计数。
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
  legacy_id: newsoa.jpos-R024
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: JpeasTartgetAccountTaskService.writeBackIssueSuccess
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 失败明细重试成功通过 issue status=2→1 的 CAS 清失败原因并更新发生时间，随后重算批次成功/失败数，并仅对 status=3 已完成批次刷新冗余计数。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 失败明细重试成功通过 issue status=2→1 的 CAS…

## 定义
失败明细重试成功通过 issue status=2→1 的 CAS 清失败原因并更新发生时间，随后重算批次成功/失败数，并仅对 status=3 已完成批次刷新冗余计数。

## 结构
- [newsoa.jpos-R024] `JpeasTartgetAccountTaskService.writeBackIssueSuccess`：失败明细重试成功通过 issue_status=2→1 的 CAS 清失败原因并更新发生时间，随后重算批次成功/失败数，并仅对 status=3 已完成批次刷新冗余计数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:342#JpeasTartgetAccountTaskService.writeBackIssueSuccess；newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyDetailMapper.xml:90#TargetIssueApplyDetail.markRetrySuccess,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
