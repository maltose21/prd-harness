---
schema_version: 1
id: SETTLEMENT-RULE-008
type: business-rule
title: settlement · 7. 红包系统核销/冲正 RPC
domain: settlement
tags:
- '7.'
- 红包系统核销
- 冲正
- RPC
- settlement
- settlement:7. 红包系统核销/冲正 RPC
summary: 7. 红包系统核销/冲正 RPC 7.1 红包核销服务（HongBaoConsumeServiceRpcImpl） 封装红包交易核销接口，3 个能力：[core:代码分析 HongBaoConsumeServiceRpcImpl.java]
  方法 下游 说明 ------ ------ ------ queryCon…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#7. 红包系统核销/冲正 RPC
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:7. 红包系统核销/冲正 RPC
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 213
  legacy_end_line: 241
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 7. 红包系统核销/冲正 RPC
  conclusion: 7. 红包系统核销/冲正 RPC 7.1 红包核销服务（HongBaoConsumeServiceRpcImpl） 封装红包交易核销接口，3 个能力：[core:代码分析 HongBaoConsumeServiceRpcImpl.java]
    方法 下游 说明 ------ ------ ------ queryCon…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 7. 红包系统核销/冲正 RPC

## 定义
7. 红包系统核销/冲正 RPC 7.1 红包核销服务（HongBaoConsumeServiceRpcImpl） 封装红包交易核销接口，3 个能力：[core:代码分析 HongBaoConsumeServiceRpcImpl.java] 方法 下游 说明 ------ ------ ------ queryCon…

## 结构
#### 7. 红包系统核销/冲正 RPC

##### 7.1 红包核销服务（HongBaoConsumeServiceRpcImpl）
封装红包交易核销接口，3 个能力：[core:代码分析 HongBaoConsumeServiceRpcImpl.java]

| 方法 | 下游 | 说明 |
|------|------|------|
| `queryConsumeHongBao` | `hongBaoConsumeService.queryConsumeHongBao` | 查可核销红包 |
| `consumeHongBao` | `hongBaoConsumeService.consumeHongBao` | 核销红包 |
| `correctHongBao` | `hongBaoConsumeService.correctHongBao` | **冲正红包** |

- 幂等：核销/冲正都以 `requestId` 作为 `uuid` 透传给红包交易（`buildSystemParam(requestId, orgName)`）。[core L146-148/183-184]
- 核销明细：`type=CONSUME_TYPE=3`(红包维度)，`bizId=hbId`，`consumeAmount`。[core transfer L298-307]
- 转赠场景固定外卖卡体系、`hbFlag="0"`(现金已下线，固定红包)、ext `TRANSFER_HONG_BAO_SCENE=1`。[core L186-189/229-232]
- **成功判定差异**：核销/查询要求 `resultCode==200`(`HONG_BAO_SUCCESS_CODE`)；**冲正额外接受 `resultCode==301`(`HONG_BAO_CORRECT_SUCCESS_CODE`)**——冲正的成功码与核销不同。[core correctHongBao L253; Constants.java HONG_BAO_SUCCESS_CODE=200, HONG_BAO_CORRECT_SUCCESS_CODE=301]
- 失败/异常统一返回 `ResultDTO(finish=false)`，不抛异常。[core L91-97/164-170]

##### 7.2 红包交易服务（HongBaoTradeServiceRpcImpl）
封装 `batchSelectHongBao`(批量试算可用/不可用红包)。试算结果分 `usableHongBaoList`/`unUsableHongBaoList`。当 `getAllHongBaoWithMockPrice=true` 时把价格/代抵扣金额改写为超大值(`999999999`)以**获取全量可用+不可用红包**。成功判定 `resultCode==200`。[core:代码分析 HongBaoTradeServiceRpcImpl.java batchSelectHongBao L65-111, modifyAmount L152-177]

**按订单回滚（2026-12 新增）**：`rollbackForOrder` 调下游 `rollbackHongBaoForUseFail`，下游请求只写 pin/orderId，不读取内部 DTO 已填的 uuid。`success=true` 或 `resultCode=318` 均视为成功；318 来自 final List 固定值，**不是当前可执行 DUCC 配置**，其下游业务含义未由本仓证明。空/非成功返回 FAIL，异常返回 SYSTEM_EXCEPTION。接口/方法注释中的“DUCC 白名单”与最终实现不一致，以实现为准。[core:代码分析 2026-12 IHongBaoTradeServiceRpc.java:19-27、HongBaoTradeServiceRpcImpl.java:68-80,131-150，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

**红包发放按订单回滚（2026-12 新增）**：`HongBaoSendRpcImplRpc.rollbackForOrder` 调 `batchRollbackHongBaoForUseFail`，固定 `rollbackType=0`，只有 `success=true` 才成功；空/非成功返回 FAIL，异常返回 SYSTEM_EXCEPTION。发放侧白名单日志不代表可执行 DUCC 配置。[core:代码分析 2026-12 IHongBaoSendServiceRpc.java:29-36、HongBaoSendRpcImplRpc.java:45-54,124-147，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

##### 7.3 选卡链路的红包试算（SelectGiftCardStrategy）
选卡试算调用红包交易 `selectHongBao` 两次：**营销赠金优先试算**（`QUERY_TAKEOUT_CARD_MARKETING_HONG_BAO`），再卡本金+普通充值赠金试算。营销赠金使用优先级高于本金/充值赠金。失败提前返回。[core:代码分析 SelectGiftCardStrategy.java selectCardAndAsset L397-613]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#7. 红包系统核销/冲正 RPC` |
