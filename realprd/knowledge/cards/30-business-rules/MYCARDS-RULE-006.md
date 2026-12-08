---
schema_version: 1
id: MYCARDS-RULE-006
type: business-rule
title: my-cards · 六、旧卡转移结果查询（轮询，含状态机）
domain: my-cards
tags:
- 六
- 旧卡转移结果查询
- 轮询
- 含状态机
- my-cards
- my-cards:六、旧卡转移结果查询（轮询，含状态机）
summary: 六、旧卡转移结果查询（轮询，含状态机） 类： GiftCardStorageQueryServiceRpcImpl （用于充值转移/退卡转移场景查询转移结果） queryCardTransferResult(CardRefundParamDTO)
  ：[core:代码分析 GiftCardStorageQuerySer…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#六、旧卡转移结果查询（轮询，含状态机）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:六、旧卡转移结果查询（轮询，含状态机）
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 273
  legacy_end_line: 285
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 六、旧卡转移结果查询（轮询，含状态机）
  conclusion: 六、旧卡转移结果查询（轮询，含状态机） 类： GiftCardStorageQueryServiceRpcImpl （用于充值转移/退卡转移场景查询转移结果） queryCardTransferResult(CardRefundParamDTO)
    ：[core:代码分析 GiftCardStorageQuerySer…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 六、旧卡转移结果查询（轮询，含状态机）

## 定义
六、旧卡转移结果查询（轮询，含状态机） 类： GiftCardStorageQueryServiceRpcImpl （用于充值转移/退卡转移场景查询转移结果） queryCardTransferResult(CardRefundParamDTO) ：[core:代码分析 GiftCardStorageQuerySer…

## 结构
#### 六、旧卡转移结果查询（轮询，含状态机）

类：`GiftCardStorageQueryServiceRpcImpl`（用于充值转移/退卡转移场景查询转移结果）

`queryCardTransferResult(CardRefundParamDTO)`：[core:代码分析 GiftCardStorageQueryServiceRpcImpl.java 38-57]
- **轮询**：`while (System.currentTimeMillis() - startTime < 1000)` 内反复调 `storageRefundService.queryStorageRefundList`。
- **终态**：`storageRefundTask.getStatus() == 6` 时 break（转移完成）。
- 成功且 task 非空 → SUCCESS 返回 CardRefundResultDTO；否则 FAIL。
- 基础参数：securityKey/systemName/channel 取自 `GiftCardPurchaseServiceRpcImpl` 静态常量，userIp 透传、serverIp 取本机。[core:代码分析 GiftCardStorageQueryServiceRpcImpl.java 72-89]
- 出参字段：pin、thirdOrderId(requestId)、refundAmount、realRefundAmount、newOrderNeedPayAmount、newOrderRealPayAmount、newOrderId。[core:代码分析 GiftCardStorageQueryServiceRpcImpl.java 59-70]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#六、旧卡转移结果查询（轮询，含状态机）` |
