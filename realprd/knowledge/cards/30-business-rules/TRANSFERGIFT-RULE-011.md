---
schema_version: 1
id: TRANSFERGIFT-RULE-011
type: business-rule
title: transfer-gift · 10. 定时任务兜底（断点续传/重…
domain: transfer-gift
tags:
- '10.'
- 定时任务兜底
- 断点续传
- 重试
- transfer-gift
- transfer-gift:10. 定时任务兜底（断点续传/重试）
summary: 10. 定时任务兜底（断点续传/重试） AsyncRechargeDaemonJob （每 5 秒，开关 metaData.isAsyncRechargeOn() ）扫描各分表待执行/needRetry 订单：超过 metaData.getRechargeRetryTimesLimit()
  → 标记终态 RETRY…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#10. 定时任务兜底（断点续传/重试）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:10. 定时任务兜底（断点续传/重试）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 431
  legacy_end_line: 438
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 10. 定时任务兜底（断点续传/重试）
  conclusion: 10. 定时任务兜底（断点续传/重试） AsyncRechargeDaemonJob （每 5 秒，开关 metaData.isAsyncRechargeOn() ）扫描各分表待执行/needRetry 订单：超过
    metaData.getRechargeRetryTimesLimit() → 标记终态 RETRY…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 10. 定时任务兜底（断点续传/重…

## 定义
10. 定时任务兜底（断点续传/重试） AsyncRechargeDaemonJob （每 5 秒，开关 metaData.isAsyncRechargeOn() ）扫描各分表待执行/needRetry 订单：超过 metaData.getRechargeRetryTimesLimit() → 标记终态 RETRY…

## 结构
#### 10. 定时任务兜底（断点续传/重试）

`AsyncRechargeDaemonJob`（每 5 秒，开关 `metaData.isAsyncRechargeOn()`）扫描各分表待执行/needRetry 订单：超过 `metaData.getRechargeRetryTimesLimit()` → 标记终态 `RETRY_FINAL_DONE`；未超限 → retryTimes+1，按活动类型经 `RechargePipLineUtils` 路由到对应 RechargeService 提交线程池续跑。重试计数存订单 ext 字段 `retryTimes`。
[core:研发文档 06-Worker定时任务.md AsyncRechargeDaemonJob/22-60]
[core:代码分析 RechargeOrderStatusEnum.java RETRY_FINAL_DONE/104 getRechargeStatusListNeedRetry/174-182]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#10. 定时任务兜底（断点续传/重试）` |
