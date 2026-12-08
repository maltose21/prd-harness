---
schema_version: 1
id: CLAIMFUND-RULE-006
type: business-rule
title: claim-fund · 5. XBP 审批回调（ClaimXbp…
domain: claim-fund
tags:
- '5.'
- XBP
- 审批回调
- ClaimXbpApiCallBackService
- claim-fund
- claim-fund:5. XBP 审批回调（ClaimXbpApiCallBackService）
summary: 5. XBP 审批回调（ClaimXbpApiCallBackService） [core:代码分析 ClaimXbpApiCallBackService.java 67-178] 线上入口 HTTP GET /api/xbp/callback
  （param 绑定），或 admin 后门 /api/xbp/admin…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#5. XBP 审批回调（ClaimXbpApiCallBackService）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:5. XBP 审批回调（ClaimXbpApiCallBackService）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 160
  legacy_end_line: 195
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. XBP 审批回调（ClaimXbpApiCallBackService）
  conclusion: 5. XBP 审批回调（ClaimXbpApiCallBackService） [core:代码分析 ClaimXbpApiCallBackService.java 67-178] 线上入口 HTTP GET /api/xbp/callback
    （param 绑定），或 admin 后门 /api/xbp/admin…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 5. XBP 审批回调（ClaimXbp…

## 定义
5. XBP 审批回调（ClaimXbpApiCallBackService） [core:代码分析 ClaimXbpApiCallBackService.java 67-178] 线上入口 HTTP GET /api/xbp/callback （param 绑定），或 admin 后门 /api/xbp/admin…

## 结构
#### 5. XBP 审批回调（ClaimXbpApiCallBackService）
[core:代码分析 ClaimXbpApiCallBackService.java 67-178]

> 线上入口 HTTP GET `/api/xbp/callback`（param 绑定），或 admin 后门 `/api/xbp/admin/callback`（md5(ticketId+yyyyMMddHHmm) 校验、强制 status=PASS）。[core:代码分析 XbpCalBackController]

##### 5.1 参数校验
- param 非空、`ticketId` 非空（Preconditions）。[ClaimXbpApiCallBackService.java 174-178]

##### 5.2 主流程（逐条分支）
```
1. xbpClientRpc.queryFlow(ticketId) 查 XBP 流程详情；data 为空 → FAIL+SYSTEM_EXCEPTION
2. 从 applicationInfo 中过滤 itemName==APPLICANT 的项取 pin
   （认款人多为非 erp 用户，故用 pin 作埋点传 XBP）
3. 查认领单 claimFundModel；为空 → FAIL+INCOMPLETE
4. 查流程节点 PENDING_REVIEW；为空 → FAIL+INCOMPLETE
5. 幂等：flowResult 已是 认款资料审核已通过/认款审核未通过 → 直接 SUCCESS（已审批）
6. XBP status == ONGOING（进行中）→ SUCCESS + ONGOING msg（不处理）
7. XBP status == WITHDRAW（撤回）→ SUCCESS + WITHDRAW msg（不处理）
8. status == REJECT（驳回）：
     - convertApprovalModify 置驳回态
     - 从 applicationFlow 中取驳回审批人的 opinion 作驳回原因
     - modify(model)；失败 → FAIL+SYSTEM_EXCEPTION；成功 → 返回
9. 审批通过：
     - 查关联订单挂到 model
     - convertApprovalModify 置审批成功态 → modify(model)；失败 → FAIL
     - remittanceEventMqProducer.sendMessage 发 MQ 通知备查系统创建认款申请单
       （一致性策略：先发消息后更新）
     - modifyByCheck(model, REVIEW_APPROVED) 推进流程节点到「核实收款信息」
```

##### 5.3 重试机制
- 回调异常时返回 `FAIL`（非 0），代码注释明确：**返回非 0 成功会触发 XBP 重试**。[core:代码分析 ClaimXbpApiCallBackService.java 167-171]
- 幂等保障：步骤 5 检查 flowResult 已审批则直接返回 SUCCESS，防重复处理。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#5. XBP 审批回调（ClaimXbpApiCallBackService）` |
