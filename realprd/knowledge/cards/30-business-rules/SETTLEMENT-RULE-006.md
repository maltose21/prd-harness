---
schema_version: 1
id: SETTLEMENT-RULE-006
type: business-rule
title: settlement · 5. 幂等机制
domain: settlement
tags:
- '5.'
- 幂等机制
- settlement
- settlement:5. 幂等机制
summary: 5. 幂等机制 结算核销域 存在两套幂等机制 ，分别用于不同链路： 5.1 核销/回滚链路：rfId 业务幂等（下游礼品卡订单服务保证） - 核销与回滚都透传 rfType=301 ( RF TYPE ) + rfId="301
  "+orderId ( RF ID PREFIX +订单号) 给礼品卡订单服务。礼品卡订…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#5. 幂等机制
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:5. 幂等机制
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 162
  legacy_end_line: 178
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. 幂等机制
  conclusion: 5. 幂等机制 结算核销域 存在两套幂等机制 ，分别用于不同链路： 5.1 核销/回滚链路：rfId 业务幂等（下游礼品卡订单服务保证） - 核销与回滚都透传 rfType=301 ( RF TYPE ) + rfId="301
    "+orderId ( RF ID PREFIX +订单号) 给礼品卡订单服务。礼品卡订…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 5. 幂等机制

## 定义
5. 幂等机制 结算核销域 存在两套幂等机制 ，分别用于不同链路： 5.1 核销/回滚链路：rfId 业务幂等（下游礼品卡订单服务保证） - 核销与回滚都透传 rfType=301 ( RF TYPE ) + rfId="301 "+orderId ( RF ID PREFIX +订单号) 给礼品卡订单服务。礼品卡订…

## 结构
#### 5. 幂等机制

结算核销域**存在两套幂等机制**，分别用于不同链路：

##### 5.1 核销/回滚链路：rfId 业务幂等（下游礼品卡订单服务保证）
- 核销与回滚都透传 `rfType=301`(`RF_TYPE`) + `rfId="301_"+orderId`(`RF_ID_PREFIX`+订单号) 给礼品卡订单服务。礼品卡订单服务以 rfId 做幂等键，**幂等由下游保证，卡中台本地不落幂等表**。[core:代码分析 BatchUseGiftCardStrategy.java L145-146; BatchRollbackGiftCardStrategy.java L130-131; UseGiftCardStrategy.java L763-764/920-921; RollbackCardGCAServiceImpl.java L129-130/148-149; Constants.java RF_TYPE=301, RF_ID_PREFIX="301_"]
- rfId 基于 orderId 拼接 → **同一订单重复核销/回滚天然落到同一幂等键**。
- **灰度单卡回滚专用协议（2026-12 新增）**：`extMap grayTag=1` 分支的礼品卡订单回滚仍使用 `rfType=301`、`rfId="301_"+orderId`，但 `giftCardAmount` 固定 `BigDecimal.ONE`，不是入参 `virtualCardAmount`，也不代表真实回滚本金金额；授权账户仅复制 `authPin`，不复制 `authCode`。红包交易内部 DTO 的 uuid 填订单号，但 RPC 实现未把它写入下游请求；资产/促销/红包发放以 pin+orderId 等订单级字段定位。[core:代码分析 2026-12 Constants.java:44-50、RollbackCardGCAServiceImpl.java:312-357、HongBaoTradeServiceRpcImpl.java:131-150，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

##### 5.2 请求防重表（RequestIdempotentManager）
- 通用防重表组件：以 `pin + bizScene + uuid` 为幂等键，先查后插，命中返回历史记录、未命中插入(`status=PROCESS`)；插入命中唯一键冲突(`DuplicateKeyException`)时回滚事务。按 pin 分 200 张表(`table.nums`)。[core:代码分析 RequestIdempotentManager.java checkRepeat L51-73, insert L91-131]
- **使用方为领取资金/转充链路**（`CreateClaimFundService`、`TransferRechargeIdempotentService`），**结算核销主链路（BatchUse/Use/Rollback）未引用此组件**。[core:代码分析 grep RequestIdempotentManager 引用范围]

> 结论：结算核销/回滚的幂等真相是「rfId 透传给下游礼品卡订单服务」，非卡中台本地防重表。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#5. 幂等机制` |
