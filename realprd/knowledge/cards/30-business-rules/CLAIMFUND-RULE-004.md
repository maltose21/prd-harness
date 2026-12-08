---
schema_version: 1
id: CLAIMFUND-RULE-004
type: business-rule
title: claim-fund · 3. 内部状态机：flowId 作状态字…
domain: claim-fund
tags:
- '3.'
- 内部状态机：flowId
- 作状态字段
- 关键发现
- claim-fund
- claim-fund:3. 内部状态机：flowId 作状态字段（关键发现）
summary: 3. 内部状态机：flowId 作状态字段（关键发现） 在拿到真正 XBP 单号之前， ClaimFundModel.flowId 被复用为 Agent/XBP 调用状态标记，全部带环境前缀（ EnvHelper.getAddEnvStr(markEnv,
  X) ）。涉及常量（ ClaimConstants ）： A…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#3. 内部状态机：flowId 作状态字段（关键发现）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:3. 内部状态机：flowId 作状态字段（关键发现）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 98
  legacy_end_line: 132
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 内部状态机：flowId 作状态字段（关键发现）
  conclusion: 3. 内部状态机：flowId 作状态字段（关键发现） 在拿到真正 XBP 单号之前， ClaimFundModel.flowId 被复用为 Agent/XBP 调用状态标记，全部带环境前缀（ EnvHelper.getAddEnvStr(markEnv,
    X) ）。涉及常量（ ClaimConstants ）： A…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 3. 内部状态机：flowId 作状态字…

## 定义
3. 内部状态机：flowId 作状态字段（关键发现） 在拿到真正 XBP 单号之前， ClaimFundModel.flowId 被复用为 Agent/XBP 调用状态标记，全部带环境前缀（ EnvHelper.getAddEnvStr(markEnv, X) ）。涉及常量（ ClaimConstants ）： A…

## 结构
#### 3. 内部状态机：flowId 作状态字段（关键发现）

在拿到真正 XBP 单号之前，`ClaimFundModel.flowId` 被复用为 Agent/XBP 调用状态标记，全部带环境前缀（`EnvHelper.getAddEnvStr(markEnv, X)`）。涉及常量（`ClaimConstants`）：`AGENT_STATUS_NEED_CALL`、`AGENT_STATUS_CALLING`、`XBP_WAITING`。

##### 3.1 flowId 状态枚举（非数据库 status，是 flowId 内的标记）

| flowId 标记 | 含义 | 写入位置 |
|------------|------|---------|
| AGENT_STATUS_NEED_CALL | 需要调用 Agent 预审 | 创建时（Agent 开关开）/ Agent 异常回退 |
| AGENT_STATUS_CALLING | 正在调用 Agent（加锁占用） | processAgentCall 抢锁 |
| XBP_WAITING | 等待 XBP 流程（待补建 XBP 单） | 创建时（开关关）/ Agent 完成/失败兜底 |
| 真实 xbpId | 已创建 XBP 单 | createFlow 调 xbpClientRpc 后回写 |

##### 3.2 Agent 预审状态流转
[core:代码分析 ClaimFundBizServiceImpl.java 532-651]

```
AGENT_STATUS_NEED_CALL
   │ processAgentCall 扫描抢锁（modify flowId=CALLING，失败则从本批次移除）
   ▼
AGENT_STATUS_CALLING
   │ agentCallAndSaveResult
   ├─ Agent 开关关 / agentConfigSet 空 → 直接置 XBP_WAITING 返回
   ├─ initAgentModel 初始化失败 → 直接置 XBP_WAITING 返回
   ├─ 调用成功 → 结果存 extendMap(EXTEND_KEY_AGENT_RESULT)，置 XBP_WAITING
   └─ 抛异常 → finally 回退 flowId=AGENT_STATUS_NEED_CALL（等待下次重试）
   ▼
XBP_WAITING（等 processExceptionForXbp 补建 XBP 单）
```

- 抢锁：单条直接执行，多条用 `commonExecutor` 线程池并行（`agentCallAndSaveResult`）。[core:代码分析 ClaimFundBizServiceImpl.java 575-581]
- 异常回退用 finally 保证；若回退（modify）本身也失败，记录严重 error 但不再抛出，避免影响其他任务。[core:代码分析 ClaimFundBizServiceImpl.java 633-649]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#3. 内部状态机：flowId 作状态字段（关键发现）` |
