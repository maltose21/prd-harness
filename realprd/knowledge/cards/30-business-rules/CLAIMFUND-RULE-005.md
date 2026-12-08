---
schema_version: 1
id: CLAIMFUND-RULE-005
type: business-rule
title: claim-fund · 4. 定时任务（扫描类）
domain: claim-fund
tags:
- '4.'
- 定时任务
- 扫描类
- claim-fund
- claim-fund:4. 定时任务（扫描类）
summary: 4. 定时任务（扫描类） 三个 Job 均为 Quartz SimpleTrigger（startDelay=1s），Trigger↔Job类↔周期↔方法映射如下。⚠️ 类名与职责倒挂 ： ClaimFundFlowRetryJob
  实为积压报警、 ClaimFundRetryCountJob 实为补建XBP，以调用…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#4. 定时任务（扫描类）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:4. 定时任务（扫描类）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 133
  legacy_end_line: 159
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 定时任务（扫描类）
  conclusion: 4. 定时任务（扫描类） 三个 Job 均为 Quartz SimpleTrigger（startDelay=1s），Trigger↔Job类↔周期↔方法映射如下。⚠️ 类名与职责倒挂 ： ClaimFundFlowRetryJob
    实为积压报警、 ClaimFundRetryCountJob 实为补建XBP，以调用…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 4. 定时任务（扫描类）

## 定义
4. 定时任务（扫描类） 三个 Job 均为 Quartz SimpleTrigger（startDelay=1s），Trigger↔Job类↔周期↔方法映射如下。⚠️ 类名与职责倒挂 ： ClaimFundFlowRetryJob 实为积压报警、 ClaimFundRetryCountJob 实为补建XBP，以调用…

## 结构
#### 4. 定时任务（扫描类）

三个 Job 均为 Quartz SimpleTrigger（startDelay=1s），Trigger↔Job类↔周期↔方法映射如下。⚠️ **类名与职责倒挂**：`ClaimFundFlowRetryJob` 实为积压报警、`ClaimFundRetryCountJob` 实为补建XBP，以调用的 biz 方法为准。[core:代码分析 spring-config-worker.xml 85-107]

| Trigger | Job 类 | 周期 | 降级开关 | 分布式锁 | 调用方法 | 作用 |
|---------|--------|------|---------|---------|---------|------|
| claimRetryTrigger | `ClaimFundFlowRetryJob` | **60s** | `claimFundRetryOn`(默认true) | 30s | `processBacklogExceptionForXbp` | 超5分钟积压**报警**（仅log.error） |
| claimRetryCountTrigger | `ClaimFundRetryCountJob` | **60s** | `claimFundRetryOn` | 30s | `processExceptionForXbp` | **补建XBP申请单** |
| claimXbpAgentAskTrigger | `ClaimFundXbpAgentAskJob` | **120s** | `xbpAgentOn`(默认false) | 2min | `processAgentCall` | 扫描待AI预审单并调Agent |

##### 4.1 processExceptionForXbp — 补建 XBP 申请单
[core:代码分析 ClaimFundBizServiceImpl.java 452-479]
- 遍历 1..tableNum 张分表，查询 `flowId == XBP_WAITING` 的认领单（pageSize 100）。
- 对每条：查关联订单 → 调 `createFlow(pin, model)` 调用 XBP 创建申请单。
- 这是创建接口注释掉内联 createFlow 后的**异步补偿入口**。

##### 4.2 processAgentCall — 扫描需调 Agent 的认款单
[core:代码分析 ClaimFundBizServiceImpl.java 531-583]
- 遍历分表，查询 `flowId == AGENT_STATUS_NEED_CALL`，抢锁后调 Agent（见 §3.2）。

##### 4.3 processBacklogExceptionForXbp — 超时积压报警
[core:代码分析 ClaimFundBizServiceImpl.java 484-526]
- 遍历分表，查询 flowId ∈ {XBP_WAITING, AGENT_STATUS_CALLING, AGENT_STATUS_NEED_CALL}。
- 筛选 `gmtCreated` 早于「当前时间 -5 分钟」的单据；存在则记录 error 日志报警（仅报警，不处理）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#4. 定时任务（扫描类）` |
