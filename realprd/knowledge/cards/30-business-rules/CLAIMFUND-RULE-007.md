---
schema_version: 1
id: CLAIMFUND-RULE-007
type: business-rule
title: claim-fund · 6. 回执消费（MQ 消费）
domain: claim-fund
tags:
- '6.'
- 回执消费
- MQ
- 消费
- claim-fund
- claim-fund:6. 回执消费（MQ 消费）
summary: 6. 回执消费（MQ 消费） 6.1 kaApplyResultConsume — KA 系统审核结果消费 [core:代码分析 ClaimFundBizServiceImpl.java 209-280] 1. dataSource
  != ClaimConstants.DATA SOURCE → 直接返回（来源过滤）…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#6. 回执消费（MQ 消费）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:6. 回执消费（MQ 消费）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 196
  legacy_end_line: 242
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 6. 回执消费（MQ 消费）
  conclusion: 6. 回执消费（MQ 消费） 6.1 kaApplyResultConsume — KA 系统审核结果消费 [core:代码分析 ClaimFundBizServiceImpl.java 209-280] 1. dataSource
    != ClaimConstants.DATA SOURCE → 直接返回（来源过滤）…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 6. 回执消费（MQ 消费）

## 定义
6. 回执消费（MQ 消费） 6.1 kaApplyResultConsume — KA 系统审核结果消费 [core:代码分析 ClaimFundBizServiceImpl.java 209-280] 1. dataSource != ClaimConstants.DATA SOURCE → 直接返回（来源过滤）…

## 结构
#### 6. 回执消费（MQ 消费）

##### 6.1 kaApplyResultConsume — KA 系统审核结果消费
[core:代码分析 ClaimFundBizServiceImpl.java 209-280]
```
1. dataSource != ClaimConstants.DATA_SOURCE → 直接返回（来源过滤）
2. status 空 / applyNo 空 / applyNo 按"-"拆分 size≤1 → 返回（脏数据过滤）
3. applyNo = split[0]，pin = split[1]
4. 查认领单；不存在 → 返回
5. operatorStatus == COMPLETE（已完成）→ 返回（幂等）
6. 查 REVIEW_APPROVED（核实收款）节点流程单；空 → 记 error 返回
7. flowResult 已是 认款款项核实成功 → 返回（已处理）
8. 构建审批信息 + modify(model) 更新单与流程
9. status 不在 KaApplyStatusEnum.getSuccessList() → 返回
10. 成功 → modifyByCheck(model, CLAIM_SUCESS) 推进到终态节点（第四节点）
```
- 注释："前三节点流程点一致，取(0)即可"——此为**查询侧取值便利**（前三节点 flowId 一致故取索引0），非存储模型；每订单实际固定 4 条流程记录（见 §14）。[ClaimFundBizServiceImpl.java 253-254]
- **外部码→flowResult 映射**（`CalimFundConvert·convertApprovalFlow 517-567`）：REVIEW_APPROVED 节点按 KA 状态——`getSuccessList`→认款款项核实成功(7)、`getRejectList`→认款款项核实失败(8)、MANUAL_PROCESSING(6)→等待人工审核(10)；CLAIM_SUCESS 节点按 sendDeal——0000→认款成功(12)、0001/0002→认款失败(13)。
- 异常时抛 RuntimeException（触发 MQ 重试）。[ClaimFundBizServiceImpl.java 276-279]

##### 6.2 sendDealConsume — 备查系统处理结果消费
[core:代码分析 ClaimFundBizServiceImpl.java 282-359]
```
1. orderId/pin 空、claId 空、dealCode 空 → 返回（必填校验）
2. 按 pin+orderId+「认款专员处理中」desc+CLAIM_SUCESS 节点查流程单
3. 流程单为空 → buildReverseProcess(claId,pin,orderId) 反向构建 → 返回
4. 取流程单(0) → claimFundId → 查认领单；不存在 → 返回
5. 查 CLAIM_SUCESS + orderId 节点流程单；空 → 记 error 返回
6. 构建流程/审批/认款单（审批人=ClaimConstants.SYSTEM），model.collectId = claId
7. **整批核实闸**：convertSendDealModify 先判该批次下**所有订单**是否都已非 PROGRESS——全核实才按 dealCode 落终态（CLAIM_FUND_END+COMPLETE），否则原样返回不落终态 [CalimFundConvert·convertSendDealModify 469-503]
8. modifyByOrderId(model) 按订单维度更新
```

##### 6.3 buildReverseProcess — send 早于 ka 的乱序补偿
[core:代码分析 ClaimFundBizServiceImpl.java 361-412]
```
- 按 pin+orderId 查订单 → claimFundIds → 反查认领单 → 过滤 PROGRESS（进行中）
- 查流程单，过滤：flowNode==REVIEW_APPROVED && orderId 匹配
  && flowResult ∈ {认款款项核实中, 等待人工审核}
- 命中且 size==1 → 抛 RuntimeException 进入重试
  （"send 异步先于 ka 流程，已存在审批流程无法反向处理，等待 ka 处理后再处理"）
- 否则记 error：该认领单流程异常
```
业务含义：备查回执（send）可能先于 KA 审核结果到达，此时不可反向处理，抛异常等 MQ 重试，依赖 KA 流程先落地。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#6. 回执消费（MQ 消费）` |
