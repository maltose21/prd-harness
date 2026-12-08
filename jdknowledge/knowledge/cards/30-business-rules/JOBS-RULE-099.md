---
schema_version: 1
id: JOBS-RULE-099
type: business-rule
title: 定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复…
domain: jobs
tags:
- 定向发豆 JOB-1 扫描 status=1 批次
- 批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止
- 校验通过按 1000 行游标生成 target_jpeas_task
- 定时任务
- 补偿
- 回刷
- 重刷
- worker
summary: 定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止，校验通过按 1000 行游标生成 target
  jpeas task，context 写 targetType=AWARD、appl…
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
  legacy_id: newsoa.jpos-R022
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 28
  legacy_end_line: 28
  last_verified_basis: legacy_last_verified
  code_anchor: TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止，校验通过按 1000 行游标生成
    target jpeas task，context 写 targetType=AWARD、appl…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复…

## 定义
定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止，校验通过按 1000 行游标生成 target jpeas task，context 写 targetType=AWARD、appl…

## 结构
- [newsoa.jpos-R022] `TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch`：定向发豆 JOB-1 扫描 status=1 批次，批次锁+主库复核+status/audit=1 CAS 置 2；活动非进行中或有效明细数与 applyPinCount 不一致则终止，校验通过按 1000 行游标生成 target_jpeas_task，context 写 targetType=AWARD、applyNo、issueReason 及两个备注。任务定义每分钟，但调度清单引用仍注释。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:62#TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch；newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32#调度清单,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
