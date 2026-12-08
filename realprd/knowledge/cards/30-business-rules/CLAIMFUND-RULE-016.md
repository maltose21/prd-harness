---
schema_version: 1
id: CLAIMFUND-RULE-016
type: business-rule
title: claim-fund · 16. 与旧 Core 的差异修正（验证…
domain: claim-fund
tags:
- '16.'
- 与旧
- Core
- 的差异修正
- 验证记录
- claim-fund
- claim-fund:16. 与旧 Core 的差异修正（验证记录）
summary: 16. 与旧 Core 的差异修正（验证记录） 1. createFlow 不在创建接口内联 ：旧 Core 描述"createClaimFund → 提交XBP审批"，实际该内联调用已注释，改为定时任务 processExceptionForXbp
  扫 XBP WAITING 异步补建。[CreateClaimFu…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#16. 与旧 Core 的差异修正（验证记录）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:16. 与旧 Core 的差异修正（验证记录）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 510
  legacy_end_line: 518
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 16. 与旧 Core 的差异修正（验证记录）
  conclusion: 16. 与旧 Core 的差异修正（验证记录） 1. createFlow 不在创建接口内联 ：旧 Core 描述"createClaimFund → 提交XBP审批"，实际该内联调用已注释，改为定时任务 processExceptionForXbp
    扫 XBP WAITING 异步补建。[CreateClaimFu…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 16. 与旧 Core 的差异修正（验证…

## 定义
16. 与旧 Core 的差异修正（验证记录） 1. createFlow 不在创建接口内联 ：旧 Core 描述"createClaimFund → 提交XBP审批"，实际该内联调用已注释，改为定时任务 processExceptionForXbp 扫 XBP WAITING 异步补建。[CreateClaimFu…

## 结构
#### 16. 与旧 Core 的差异修正（验证记录）

1. **createFlow 不在创建接口内联**：旧 Core 描述"createClaimFund → 提交XBP审批"，实际该内联调用已注释，改为定时任务 processExceptionForXbp 扫 XBP_WAITING 异步补建。[CreateClaimFundService.java 106-110]
2. **新增 Agent 智能预审环节**：旧 Core 的 ClaimFundXbpAgentAskJob 实为 processAgentCall + agentCallAndSaveResult，含 NEED_CALL/CALLING/WAITING 状态机与失败回退重试，旧 Core 未展开。[ClaimFundBizServiceImpl.java 531-651]
3. **分表数非固定 200**：旧 Core 写"200 分表"，代码实际由 `${table.nums}` 配置驱动，分表索引 4 位（%04d）。[ClaimFundBizServiceImpl.java 454,487]
4. **备查创建 RPC 为空实现**：CollectImportServiceRpcImpl.importCollect 当前注释为空，备查申请单创建实际经 MQ 驱动。[CollectImportServiceRpcImpl.java 28-36]
5. **状态枚举以代码为准**：旧 Core 的状态流转为概括描述，实际终态/节点见 §10（ClaimFundFlowEnum 4 节点 + ClaimFundStatusEnum 4 终态 + ClaimFunFlowStatusEnum 13 状态码）。

> ⚠️ 待产研讨论项：(a) ClaimFunFlowResultEnum.VERIFIED 的 isFinalState="reject" 疑似复制错误；(b) ClaimFundFlowEnum.CLAIM_SUCESS 注释"xbp审核失败"与实际"认款成功"不符；(c) ClaimFundResultCodeEnum code=777 多义复用。三者均为代码层瑕疵，不影响 PRD 业务结论，但产研需确认。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#16. 与旧 Core 的差异修正（验证记录）` |
