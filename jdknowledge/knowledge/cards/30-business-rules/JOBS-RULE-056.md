---
schema_version: 1
id: JOBS-RULE-056
type: business-rule
title: 活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口
domain: jobs
tags:
- 活动到期提醒由服务扫描到期活动并通知
- 提醒需求需写时间窗口
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口
confidence: tentative
source_refs:
- applications/jpos.work/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos.work-R001
  legacy_type: rule
  legacy_path: applications/jpos.work/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityExpiredService.doActivityExpiredService
  source: code
  repo: jpos.work
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口

## 定义
活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口

## 结构
- [jpos.work-R001] `ActivityExpiredService.doActivityExpiredService`：活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos.work/system_facts/business-rules.md#业务规则要点` |
