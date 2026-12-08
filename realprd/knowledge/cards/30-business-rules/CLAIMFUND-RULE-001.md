---
schema_version: 1
id: CLAIMFUND-RULE-001
type: business-rule
title: claim-fund · 0. 模块概览
domain: claim-fund
tags:
- '0.'
- 模块概览
- claim-fund
- claim-fund:0. 模块概览
summary: 0. 模块概览 认款（资金认领）支持用户对"已汇款但系统未匹配"的款项发起认领，经 XBP 审批 + 备查系统核款后完成认款。整体是一个 多阶段异步状态流转 链路：创建认领单 → （可选）Agent 智能预审 → XBP 人工审批
  → 发 MQ 通知备查系统创建认款申请 → 备查/KA 核款回执 → 终态。 关键实现…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#0. 模块概览
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:0. 模块概览
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 8
  legacy_end_line: 19
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 0. 模块概览
  conclusion: 0. 模块概览 认款（资金认领）支持用户对"已汇款但系统未匹配"的款项发起认领，经 XBP 审批 + 备查系统核款后完成认款。整体是一个 多阶段异步状态流转 链路：创建认领单 → （可选）Agent 智能预审 → XBP
    人工审批 → 发 MQ 通知备查系统创建认款申请 → 备查/KA 核款回执 → 终态。 关键实现…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 0. 模块概览

## 定义
0. 模块概览 认款（资金认领）支持用户对"已汇款但系统未匹配"的款项发起认领，经 XBP 审批 + 备查系统核款后完成认款。整体是一个 多阶段异步状态流转 链路：创建认领单 → （可选）Agent 智能预审 → XBP 人工审批 → 发 MQ 通知备查系统创建认款申请 → 备查/KA 核款回执 → 终态。 关键实现…

## 结构
#### 0. 模块概览

认款（资金认领）支持用户对"已汇款但系统未匹配"的款项发起认领，经 XBP 审批 + 备查系统核款后完成认款。整体是一个**多阶段异步状态流转**链路：创建认领单 → （可选）Agent 智能预审 → XBP 人工审批 → 发 MQ 通知备查系统创建认款申请 → 备查/KA 核款回执 → 终态。

关键实现特征（与旧 Core 的重要差异，已用代码验证）：
1. **创建接口不再内联调用 XBP 创建**——`CreateClaimFundService.doBusiness` 中 `createFlow` 调用已被注释（`CreateClaimFundService.java:106-110`），改为定时任务扫描 `XBP_WAITING` 状态异步补建 XBP 单。
2. **`flowId` 字段在拿到真正 XBP 单号前被复用为"状态标记字段"**（`ClaimFundHelper.java:13` 注释明确），承载 Agent 调用状态机。
3. **新增 Agent（AI）智能预审环节**——在进入 XBP 前可调用外部 Agent 工作流给出审核建议（`ClaimFundBizServiceImpl.processAgentCall/agentCallAndSaveResult`）。
4. **备查申请单创建 RPC 当前为空实现**——`CollectImportServiceRpcImpl.importCollect` 方法体被注释，当前直接返回成功（`CollectImportServiceRpcImpl.java:28-36`）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#0. 模块概览` |
