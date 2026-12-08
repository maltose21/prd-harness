---
schema_version: 1
id: JOBS-RULE-055
type: business-rule
title: jpos.work · business-rules · 业务规则…
domain: jobs
tags:
- business-rules
- 业务规则要点
- jobs
- jpos.work:business-rules#业务规则要点
summary: 业务规则要点 - [jpos.work-R001] ActivityExpiredService.doActivityExpiredService ：活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口(last verified:2026-11-02)。
  - [jpos.work-R002] Activity…
confidence: tentative
source_refs:
- applications/jpos.work/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos.work:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jpos.work/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jpos.work
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jpos.work-R001] ActivityExpiredService.doActivityExpiredService ：活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口(last
    verified:2026-11-02)。 - [jpos.work-R002] Activity…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jpos.work · business-rules · 业务规则…

## 定义
业务规则要点 - [jpos.work-R001] ActivityExpiredService.doActivityExpiredService ：活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口(last verified:2026-11-02)。 - [jpos.work-R002] Activity…

## 结构
#### 业务规则要点

- [jpos.work-R001] `ActivityExpiredService.doActivityExpiredService`：活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口(last_verified:2026-11-02)。
- [jpos.work-R002] `ActivityExpiredService.doActivityExpiredErpService`：7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件(last_verified:2026-11-02)。
- [jpos.work-R003] `ActivityExpiredService.sendDongDong`：咚咚是活动提醒通道之一，PRD 需说明触达对象(last_verified:2026-11-02)。
- [jpos.work-R004] `ActivityExpiredService.sendMail`：邮件也是提醒通道，关注人邮箱来自活动配置(last_verified:2026-11-02)。
- [jpos.work-R005] `BusinessTaskService.updateBusinessTaskLock`：BusinessTask 执行前会锁定，批任务需关注并发(last_verified:2026-11-02)。
- [jpos.work-R006] `TaskService.updateMQTaskSucc`：MQTask 成功后更新状态，失败补偿依赖任务状态准确(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos.work/system_facts/business-rules.md#业务规则要点` |
