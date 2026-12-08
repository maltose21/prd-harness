---
schema_version: 1
id: RECHARGE-RULE-011
type: business-rule
title: recharge · 11. 异步重试机制（AsyncRechar…
domain: recharge
tags:
- '11.'
- 异步重试机制
- AsyncRechargeDaemonJob
- recharge
- recharge:11. 异步重试机制（AsyncRechargeDaemonJob）
summary: 11. 异步重试机制（AsyncRechargeDaemonJob） Quartz 定时任务，断点续传/补偿。 [core:代码分析 AsyncRechargeDaemonJob.java 37-126] - 触发：Quartz
  SimpleTrigger，startDelay=1s， repeatInterval=…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#11. 异步重试机制（AsyncRechargeDaemonJob）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:11. 异步重试机制（AsyncRechargeDaemonJob）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 293
  legacy_end_line: 302
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 11. 异步重试机制（AsyncRechargeDaemonJob）
  conclusion: 11. 异步重试机制（AsyncRechargeDaemonJob） Quartz 定时任务，断点续传/补偿。 [core:代码分析 AsyncRechargeDaemonJob.java 37-126] - 触发：Quartz
    SimpleTrigger，startDelay=1s， repeatInterval=…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 11. 异步重试机制（AsyncRechar…

## 定义
11. 异步重试机制（AsyncRechargeDaemonJob） Quartz 定时任务，断点续传/补偿。 [core:代码分析 AsyncRechargeDaemonJob.java 37-126] - 触发：Quartz SimpleTrigger，startDelay=1s， repeatInterval=…

## 结构
#### 11. 异步重试机制（AsyncRechargeDaemonJob）

Quartz 定时任务，断点续传/补偿。`[core:代码分析 AsyncRechargeDaemonJob.java 37-126]`
- 触发：Quartz SimpleTrigger，startDelay=1s，`repeatInterval=5000ms`（每 5 秒触发一次），jobData timeout=30。`[core:代码分析 spring-config-worker.xml 77-83]`
- 注解 `@PersistJobDataAfterExecution @DisallowConcurrentExecution`，开关 `asyncRechargeOn` 关闭即降级。`[core:代码分析 AsyncRechargeDaemonJob.java 69-72]`
- 缓存锁 `tryLock(key, asyncRechargeTaskLockPeriod 秒)` 避免并发执行。`[core:代码分析 AsyncRechargeDaemonJob.java 73-78]`
- 遍历全部分表（table.nums），逐表 `pullSubmitableOrderList`：扫描 needRetry 状态 + 停留超过 scanPeriod（默认60秒）的订单，每页 100 条。`[core:代码分析 AsyncRechargeDaemonJob.java processTable 96-126][core:代码分析 CardRechargeOrderService.java pullSubmitableOrderList 195-215]`
- 重试上限判断：ext 中 retryTimes ≥ `rechargeRetryTimesLimit`（默认5）→ 置 RETRY_FINAL_DONE，并把终态前状态记入 RETRY_FINAL_MSG；否则 retryTimes+1 后通过线程池重新执行 doSubmitRecharge。`[core:代码分析 AsyncRechargeDaemonJob.java processTable 107-123]`
- 重试时按活动类型重新路由 RechargeService（下单/履约链路）。`[core:代码分析 AsyncRechargeDaemonJob.java 122-123]`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#11. 异步重试机制（AsyncRechargeDaemonJob）` |
