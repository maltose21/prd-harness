---
schema_version: 1
id: CLAIMFUND-INT-001
type: integration
title: claim-fund · 9. RPC 依赖
domain: claim-fund
tags:
- '9.'
- RPC
- 依赖
- claim-fund
- claim-fund:9. RPC 依赖
summary: 9. RPC 依赖 依赖系统 接口/方法 同步/异步 说明 --------- ---------- ---------- ------ XBP（审批平台） IXbpClientRpc.createXbp / queryFlow
  / searchByPin 同步 基于 XbpClient SDK 的 TicketSe…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#9. RPC 依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: claim-fund:9. RPC 依赖
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 288
  legacy_end_line: 318
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 9. RPC 依赖

## 定义
9. RPC 依赖 依赖系统 接口/方法 同步/异步 说明 --------- ---------- ---------- ------ XBP（审批平台） IXbpClientRpc.createXbp / queryFlow / searchByPin 同步 基于 XbpClient SDK 的 TicketSe…

## 结构
#### 9. RPC 依赖

| 依赖系统 | 接口/方法 | 同步/异步 | 说明 |
|---------|----------|----------|------|
| XBP（审批平台） | IXbpClientRpc.createXbp / queryFlow / searchByPin | 同步 | 基于 XbpClient SDK 的 TicketService |
| 备查系统（查询） | ICollectImportRpc.queryCollectFundInfo → CollectImportService.collectsQuery | 同步 | 查备查资金信息（金额/汇款人） |
| 备查系统（创建） | ICollectImportServiceRpc.importCollect | — | **当前空实现**（方法体注释），返回 SUCCESS |
| 用户中心 | IUserResourceRpc.queryUserInfo / queryBPinUserInfo / getUserAuthInfo | 同步 | 判 bPin/cPin、查企业主体、查实名 |
| Agent（AI工作流） | IAgentRpc.askAndPollingWorkFlowResponse | 同步轮询 | 智能预审 |
| 备查系统（MQ） | remittanceEventMqProducer.sendMessage | 异步 | XBP 通过后通知创建认款申请单 |

##### XBP 客户端实现（XbpClientRpcImpl）
[core:代码分析 XbpClientRpcImpl.java 34-153]
- `createXbp`：解析 xbpJsonConfig → CreateParam，构建 XbpClient(apiUser, apiSign, env) → TicketService.create → ticketId；异常抛 RuntimeException。
- `queryFlow`：TicketService.get(flowId) → Ticket → 转 XbpClientTicketDTO；异常 buildFail。
- `searchByPin`：TicketService.search(username, [processId], limit)。
- 环境 `buildXbpEnv`：TEST / PRE / PRO，默认 TEST。[XbpClientRpcImpl.java 92-101]
- 连接配置 `@LafValue("xbpConfig")`（DUCC/Laf 动态配置，含 xbpApiUser/xbpApiSign/env）。[XbpClientRpcImpl.java 43-44]

##### 备查查询防腐层（CollectImportRpcImpl）
[core:代码分析 CollectImportRpcImpl.java 42-73]
- `queryCollectFundInfo`：调 `collectImportService.collectsQuery`，捕获 `Throwable` 兜底为 `SYSTEM_RPC` 错误码。
- 出参 QueryCollectResponseDTO 关键字段：amount（金额）、amountUser（汇款人/付款方）。[ClaimFundBizServiceImpl.java 716-723]

##### 备查创建（CollectImportServiceRpcImpl）— 当前空实现
[core:代码分析 CollectImportServiceRpcImpl.java 24-45]
- `importCollect` 方法体全部注释，当前直接返回 SUCCESS。常量 `XBP_SUCCESS = 0`。
- ⚠️ 备查申请单的实际创建当前由 §5.2 步骤 9 的 MQ（remittanceEventMqProducer）驱动，**不经此 RPC**。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#9. RPC 依赖` |
