---
schema_version: 1
id: JOBS-RULE-057
type: business-rule
title: 7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件
domain: jobs
tags:
- 7 天内将过期的进行中活动会通过咚咚提醒 ERP
- 活动状态是筛选条件
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件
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
  legacy_id: jpos.work-R002
  legacy_type: rule
  legacy_path: applications/jpos.work/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityExpiredService.doActivityExpiredErpService
  source: code
  repo: jpos.work
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件

## 定义
7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件

## 结构
- [jpos.work-R002] `ActivityExpiredService.doActivityExpiredErpService`：7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos.work/system_facts/business-rules.md#业务规则要点` |
