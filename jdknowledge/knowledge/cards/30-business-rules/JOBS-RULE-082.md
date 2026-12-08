---
schema_version: 1
id: JOBS-RULE-082
type: business-rule
title: 定向投放任务按活动加分布式锁防多机重复处理
domain: jobs
tags:
- 定向投放任务按活动加分布式锁防多机重复处理
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
- 调度
summary: 定向投放任务按活动维度加 Jimdb 分布式锁（key=target task lock key:{活动id}，持锁半小时过期兜底，处理完即释放），同一活动同一时刻只允许一台机器处理；多机部署下不能假设任务只会被单机执行，PRD
  涉及定向投放批处理时需说明防重口径
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-11-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R012
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: JpeasTargetTaskServiceImpl.doJpeasTaskJob
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newsoa.jpos
  conclusion: 定向投放任务按活动维度加 Jimdb 分布式锁（key=target task lock key:{活动id}，持锁半小时过期兜底，处理完即释放），同一活动同一时刻只允许一台机器处理；多机部署下不能假设任务只会被单机执行，PRD
    涉及定向投放批处理时需说明防重口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定向投放任务按活动加分布式锁防多机重复处理

## 定义
定向投放任务按活动维度加 Jimdb 分布式锁（key=target task lock key:{活动id}，持锁半小时过期兜底，处理完即释放），同一活动同一时刻只允许一台机器处理；多机部署下不能假设任务只会被单机执行，PRD 涉及定向投放批处理时需说明防重口径

## 结构
- [newsoa.jpos-R012] `JpeasTargetTaskServiceImpl.doJpeasTaskJob`：定向投放任务按活动维度加 Jimdb 分布式锁（key=target_task_lock_key:{活动id}，持锁半小时过期兜底，处理完即释放），同一活动同一时刻只允许一台机器处理；多机部署下不能假设任务只会被单机执行，PRD 涉及定向投放批处理时需说明防重口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-11-newsoa.jpos` |
