---
schema_version: 1
id: CLAIMFUND-RULE-009
type: business-rule
title: claim-fund · 8. Agent 智能预审参数初始化（i…
domain: claim-fund
tags:
- '8.'
- Agent
- 智能预审参数初始化
- initAgentModel
- claim-fund
- claim-fund:8. Agent 智能预审参数初始化（initAgentModel）
summary: 8. Agent 智能预审参数初始化（initAgentModel） [core:代码分析 ClaimFundBizServiceImpl.java 671-728] 构建 ClaimFundAgentAskModel ，逐字段映射
  + 多源查询， 任一环节失败置 initDone=FALSE 终止 AI 审核 （兜…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#8. Agent 智能预审参数初始化（initAgentModel）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:8. Agent 智能预审参数初始化（initAgentModel）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 267
  legacy_end_line: 287
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 8. Agent 智能预审参数初始化（initAgentModel）
  conclusion: 8. Agent 智能预审参数初始化（initAgentModel） [core:代码分析 ClaimFundBizServiceImpl.java 671-728] 构建 ClaimFundAgentAskModel
    ，逐字段映射 + 多源查询， 任一环节失败置 initDone=FALSE 终止 AI 审核 （兜…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 8. Agent 智能预审参数初始化（i…

## 定义
8. Agent 智能预审参数初始化（initAgentModel） [core:代码分析 ClaimFundBizServiceImpl.java 671-728] 构建 ClaimFundAgentAskModel ，逐字段映射 + 多源查询， 任一环节失败置 initDone=FALSE 终止 AI 审核 （兜…

## 结构
#### 8. Agent 智能预审参数初始化（initAgentModel）
[core:代码分析 ClaimFundBizServiceImpl.java 671-728]

构建 `ClaimFundAgentAskModel`，逐字段映射 + 多源查询，**任一环节失败置 initDone=FALSE 终止 AI 审核**（兜底进 XBP）：

| Agent 字段 | 来源 |
|-----------|------|
| remittanceCompany | claimFundModel.remittanceCompany |
| remittanceAmount | claimFundModel.totalAmount（金额转字符串） |
| beneficiaryAccount | claimFundModel.transferAccount |
| orderPin | claimFundModel.pin |
| proxyPaymentUrl | claimFundModel.voucherImgList（凭证图片） |
| orderType + 主体信息 | 查用户信息：bPin → "企业"+企业主体名；cPin → "个人"+实名姓名 |
| backupRemittanceAmount / backupRemittanceCompany | 备查系统 queryCollectFundInfo(collectId) 的金额/汇款人 |

失败终止条件（任一）：查用户信息失败/为空；bPin 但企业主体 NAME 缺失；cPin 但未实名认证（authConfirm≠true）或姓名为空；备查信息查询失败/为空；备查金额或汇款人为空。

调用：`buildAgentRequestDTO` 用 `metaData.getAgentConfigSet().get(0)`（agentToken/proxyErp/agentId/workFlowId/最大轮询时间/轮询间隔），经 `agentRpc.askAndPollingWorkFlowResponse` 同步轮询。[ClaimFundBizServiceImpl.java 612-665]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#8. Agent 智能预审参数初始化（initAgentModel）` |
