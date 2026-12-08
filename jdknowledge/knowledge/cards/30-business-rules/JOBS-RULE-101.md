---
schema_version: 1
id: JOBS-RULE-101
type: business-rule
title: 定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；…
domain: jobs
tags:
- 定向发豆 JOB-2 扫描执行中批次
- 主库分别统计成功/失败明细；两者合计小于申请数则下轮
- 大于则数据异常待人工
- 定时任务
- 补偿
- 回刷
- 重刷
- worker
summary: 定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；两者合计小于申请数则下轮，大于则数据异常待人工，等于才 CAS status=2→3 并写计数；任务定义每 10 分钟，但调度清单引用仍注释。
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
  legacy_id: newsoa.jpos-R025
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/events.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: TargetIssueReconcileServiceImpl.reconcileOneBatch
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newsoa.jpos
  conclusion: 定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；两者合计小于申请数则下轮，大于则数据异常待人工，等于才 CAS status=2→3 并写计数；任务定义每 10 分钟，但调度清单引用仍注释。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；…

## 定义
定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；两者合计小于申请数则下轮，大于则数据异常待人工，等于才 CAS status=2→3 并写计数；任务定义每 10 分钟，但调度清单引用仍注释。

## 结构
- [newsoa.jpos-R025] `TargetIssueReconcileServiceImpl.reconcileOneBatch`：定向发豆 JOB-2 扫描执行中批次，主库分别统计成功/失败明细；两者合计小于申请数则下轮，大于则数据异常待人工，等于才 CAS status=2→3 并写计数；任务定义每 10 分钟，但调度清单引用仍注释。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueReconcileServiceImpl.java:83#TargetIssueReconcileServiceImpl.reconcileOneBatch；newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:33#调度清单,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/events.md#代码同步2026-12-08-newsoa.jpos` |
