---
schema_version: 1
id: RECHARGE-RULE-016
type: business-rule
title: recharge · 17. 与原 Core 文件的差异修正
domain: recharge
tags:
- '17.'
- 与原
- Core
- 文件的差异修正
- recharge
- recharge:17. 与原 Core 文件的差异修正
summary: 17. 与原 Core 文件的差异修正 - 状态机命名纠正 ：原文件记载的 RESOURCE LOCK SUCCESS / ORDER SUCCESS / DUI ZHANG SUCCESS(对账成功) / GIFT CARD
  CHARGE COMPLETE(本金到账) / FINAL 等状态名在代码中不存在。实际状…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#17. 与原 Core 文件的差异修正
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:17. 与原 Core 文件的差异修正
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 399
  legacy_end_line: 405
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 17. 与原 Core 文件的差异修正
  conclusion: 17. 与原 Core 文件的差异修正 - 状态机命名纠正 ：原文件记载的 RESOURCE LOCK SUCCESS / ORDER SUCCESS / DUI ZHANG SUCCESS(对账成功) / GIFT
    CARD CHARGE COMPLETE(本金到账) / FINAL 等状态名在代码中不存在。实际状…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 17. 与原 Core 文件的差异修正

## 定义
17. 与原 Core 文件的差异修正 - 状态机命名纠正 ：原文件记载的 RESOURCE LOCK SUCCESS / ORDER SUCCESS / DUI ZHANG SUCCESS(对账成功) / GIFT CARD CHARGE COMPLETE(本金到账) / FINAL 等状态名在代码中不存在。实际状…

## 结构
#### 17. 与原 Core 文件的差异修正

- **状态机命名纠正**：原文件记载的 `RESOURCE_LOCK_SUCCESS / ORDER_SUCCESS / DUI_ZHANG_SUCCESS(对账成功) / GIFT_CARD_CHARGE_COMPLETE(本金到账) / FINAL` 等状态名在代码中不存在。实际状态机以本文件第8节 RechargeOrderStatusEnum 为准（如 freezeSuccess/preAllocateSuccess/submitOrderSuccess/rechargeOrderComplete 等）。`[core:代码分析 RechargeOrderStatusEnum.java（domain）]`
- **异步任务参数纠正**：原文件称"每5秒扫描INIT状态订单"。实际为 Quartz SimpleTrigger，`repeatInterval=5000ms`——确实每 5 秒触发一次任务（触发周期）；每次触发扫描的是 needRetry=true 状态且 `update_time` 停留超过 scanPeriod（默认60秒）的订单（筛选条件），并非仅 INIT。即"每5秒跑一次"为触发维度、"只扫60s前的中间态"为筛选维度，两者并存不矛盾。`[core:代码分析 spring-config-worker.xml 82 repeatInterval=5000][core:代码分析 AsyncRechargeDaemonJob.java][core:代码分析 MetaData.java 435-451]`
- **幂等组件纠正**：原文件称通过 `RequestIdempotentManager` 防重。实际入口防重由 `transferRechargeIdempotentService.checkTransaction/completeTransaction`（pin+uuid 落库）+ 分布式锁 + 提单反查 共同保障。`[core:代码分析 SubmitGiftCardRechargeStrategy.java 335-347]`
- **分表数纠正**：原文件称固定"200张分表"。代码中分表数由配置 `table.nums` 注入，非硬编码常量。`[core:代码分析 CardRechargeOrderService.java 34-35]`
- 原"活动类型 40+ 种""操作类型全景"基本准确，本文件补全为可验证的枚举明细与双重门控机制。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#17. 与原 Core 文件的差异修正` |
