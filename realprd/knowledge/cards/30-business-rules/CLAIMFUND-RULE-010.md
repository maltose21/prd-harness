---
schema_version: 1
id: CLAIMFUND-RULE-010
type: business-rule
title: claim-fund · 10. 状态机与枚举
domain: claim-fund
tags:
- '10.'
- 状态机与枚举
- claim-fund
- claim-fund:10. 状态机与枚举
summary: 10. 状态机与枚举 10.1 流程节点 ClaimFundFlowEnum（认款单流程，4 节点） [core:代码分析 ClaimFundFlowEnum.java 6-26] 枚举 text 阶段含义 ------ ------
  --------- CLAIM COMMIT 提交认款信息 前台调用后更新状态 P…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#10. 状态机与枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:10. 状态机与枚举
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 319
  legacy_end_line: 423
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 10. 状态机与枚举
  conclusion: 10. 状态机与枚举 10.1 流程节点 ClaimFundFlowEnum（认款单流程，4 节点） [core:代码分析 ClaimFundFlowEnum.java 6-26] 枚举 text 阶段含义 ------
    ------ --------- CLAIM COMMIT 提交认款信息 前台调用后更新状态 P…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 10. 状态机与枚举

## 定义
10. 状态机与枚举 10.1 流程节点 ClaimFundFlowEnum（认款单流程，4 节点） [core:代码分析 ClaimFundFlowEnum.java 6-26] 枚举 text 阶段含义 ------ ------ --------- CLAIM COMMIT 提交认款信息 前台调用后更新状态 P…

## 结构
#### 10. 状态机与枚举

##### 10.1 流程节点 ClaimFundFlowEnum（认款单流程，4 节点）
[core:代码分析 ClaimFundFlowEnum.java 6-26]

| 枚举 | text | 阶段含义 |
|------|------|---------|
| CLAIM_COMMIT | 提交认款信息 | 前台调用后更新状态 |
| PENDING_REVIEW | 审核认款信息 | 已创建 XBP，未接收审核结果 |
| REVIEW_APPROVED | 核实收款信息 | XBP 审核成功，进入核款 |
| CLAIM_SUCESS | 认款成功 | 终态（注释写"xbp审核失败"系笔误，实为认款成功终态） |

节点推进路径：CLAIM_COMMIT → PENDING_REVIEW →（XBP 通过）REVIEW_APPROVED →（核款回执）CLAIM_SUCESS。

##### 10.2 流程状态 ClaimFunFlowStatusEnum（flowResult 取值，code-desc）
[core:代码分析 ClaimFunFlowStatusEnum.java 8-21]

| code | desc | 出现环节 |
|------|------|---------|
| 1 | 进行中 | PROGRESS |
| 2 | 提交认款信息 | 创建 |
| 3 | 认款资料待审核 | XBP 待审 |
| 4 | 认款资料审核已通过 | XBP 通过 |
| 5 | 认款审核未通过 | XBP 驳回 |
| 6 | 认款款项核实中 | 核款进行 |
| 7 | 认款款项核实成功 | 核款成功 |
| 8 | 认款款项核实失败 | 核款失败 |
| 9 | 认款专员处理中 | 专员介入 |
| 10 | 等待人工审核 | 转人工 |
| 12 | 认款成功 | 终态 |
| 13 | 认款失败 | 终态 |
| 14 | 部分认款成功 | 终态（部分） |

> 注意：code 缺 11；提供 getByCode/getByDesc/getAllOptions（下拉用）。

##### 10.3 认款单状态 ClaimFundStatusEnum（含终态标记）
[core:代码分析 ClaimFundStatusEnum.java 6-41]

| 枚举 | isFinalState | text |
|------|-------------|------|
| PENDING_REVIEW | false | 已申请待审核 |
| UNDER_REVIEW | false | 审核中 |
| REVIEW_APPROVED | false | 审核通过 |
| REVIEW_REJECTED | **true** | 审核驳回（终态） |
| FUND_CLAIMING | false | 认款中 |
| FUND_ICLAIM_SUCCESS | **true** | 认款成功（终态） |
| FUND_CLAIM_FAILED | **true** | 认款失败（终态） |
| CLAIM_FUND_END | **true** | 认款单已结束（终态） |

终态共 4 个：审核驳回 / 认款成功 / 认款失败 / 认款单已结束。

##### 10.4 流程结果 ClaimFunFlowResultEnum
[core:代码分析 ClaimFunFlowResultEnum.java 3-11]

| 枚举 | isFinalState 字段值 | text |
|------|-------------------|------|
| PROGRESS | progress | 进行中 |
| XBP_SUCCESS | success | 审批完成 |
| XBP_REJECT | reject | 审批驳回 |
| VERIFIED | reject | 已核实 |
| VERIFIED_REJECT | reject | 驳回 |

> ⚠️ 代码瑕疵：VERIFIED 的 isFinalState 字段被赋值 "reject"（疑似复制错误），PRD/产研讨论时需留意。

##### 10.5 结果码 ClaimFundResultCodeEnum
[core:代码分析 ClaimFundResultCodeEnum.java 3-15]

| code | 枚举 | text |
|------|------|------|
| 0 | SUCCESS | 成功 |
| -3 | INCOMPLETE | 数据不完整 |
| -2 | INVALID | 参数无效 |
| -1 | FAIL | 失败 |
| 1 | ACCEPTED | 受理成功 |
| 999 | SYSTEM_EXCEPTION | 服务内部异常 |
| 888 | SYSTEM_DEGRADATION | 服务降级 |
| 777 | REPEAT | 重复操作 |
| 777 | LIMIT_ENTRIES | 服务端限制条数20 |
| 777 | PARAMETER_ERROR | 参数异常 |
| 777 | PRESENCE_GREATER_ONE | 存在大于1条在途订单 |

> 注意：code=777 被多个语义复用，调用端需结合 text 区分。

##### 10.6 OperatorStatusEnum（认领单操作态）
[core:代码分析 ClaimFundBizServiceImpl.java 238/383, CreateClaimFundService.java 131]
- `PROGRESS`（进行中）、`COMPLETE`（已完成），通过 `isFinalState()` 取值参与过滤；用于幂等判断与查询过滤（只取进行中单）。

##### 10.7 XbpStatusEnum（XBP 回调状态，回调内分支用）
[core:代码分析 ClaimXbpApiCallBackService.java 108-127]
- ONGOING（进行中，不处理）、WITHDRAW（撤回，不处理）、REJECT（驳回）、其余视为审批通过。

##### 10.8 KaApplyStatusEnum（KA 审核状态，8值 + 3分组）
[core:代码分析 KaApplyStatusEnum]
- UNPROCESSED(0)｜SUCCESS(1)｜FAILED(2)｜PROCESSING(3)｜REJECTED(4)｜CLAIMING(5)｜MANUAL_PROCESSING(6)｜CANCELLED(7)。
- `getSuccessList()` = {1,3,5}（SUCCESS/PROCESSING/CLAIMING）→ 视为款项核实成功。
- `getRejectList()` = {0,2,4,7}（UNPROCESSED/FAILED/REJECTED/CANCELLED）→ 视为失败。
- `getIntermediateList()` = {6,5,0,3}。
- MANUAL_PROCESSING(6) 单独映射 → WAIT_FOR_MANUAL_REVIEW(10)。

##### 10.9 SendDealCodeEnum（备查处理码，3值）
[core:代码分析 SendDealCodeEnum]
- DEAL_SUCCESS("0000") 成功｜REJECT_STATUS("0001") 驳回｜INVALID_STATUS("0002") 无效。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#10. 状态机与枚举` |
