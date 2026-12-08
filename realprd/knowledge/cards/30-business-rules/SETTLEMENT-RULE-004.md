---
schema_version: 1
id: SETTLEMENT-RULE-004
type: business-rule
title: settlement · 3. 批量核销主流程（BatchUseG…
domain: settlement
tags:
- '3.'
- 批量核销主流程
- BatchUseGiftCardStrategy
- settlement
- settlement:3. 批量核销主流程（BatchUseGiftCardStrategy）
summary: 3. 批量核销主流程（BatchUseGiftCardStrategy） 批量核销逻辑相对单卡 简单 ：不拆本金/赠金并行，直接组装混合提单参数下发礼品卡订单服务一次性处理。 步骤 ： 1. checkParam ：param、originId、orderUseCards
  非空；逐 order 校验 products…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#3. 批量核销主流程（BatchUseGiftCardStrategy）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:3. 批量核销主流程（BatchUseGiftCardStrategy）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 90
  legacy_end_line: 108
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 批量核销主流程（BatchUseGiftCardStrategy）
  conclusion: 3. 批量核销主流程（BatchUseGiftCardStrategy） 批量核销逻辑相对单卡 简单 ：不拆本金/赠金并行，直接组装混合提单参数下发礼品卡订单服务一次性处理。 步骤 ： 1. checkParam ：param、originId、orderUseCards
    非空；逐 order 校验 products…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 3. 批量核销主流程（BatchUseG…

## 定义
3. 批量核销主流程（BatchUseGiftCardStrategy） 批量核销逻辑相对单卡 简单 ：不拆本金/赠金并行，直接组装混合提单参数下发礼品卡订单服务一次性处理。 步骤 ： 1. checkParam ：param、originId、orderUseCards 非空；逐 order 校验 products…

## 结构
#### 3. 批量核销主流程（BatchUseGiftCardStrategy）

批量核销逻辑相对单卡**简单**：不拆本金/赠金并行，直接组装混合提单参数下发礼品卡订单服务一次性处理。

**步骤**：
1. `checkParam`：param、originId、orderUseCards 非空；逐 order 校验 products、order、orderId、orgId、totalAmount 非空；businessEnv.pin 非空。[core:代码分析 BatchUseGiftCardStrategy.java checkParam L45-59]
2. `buildSubmitMixParam`：组装 `BatchSubmitMixParam` = 订单卡参数列表 + 业务参数 + 业务环境。[core L106-112]
3. 逐 `OrderUseCardVO` 组装 `OrderAndCardParam`：
   - `MixOrderParam`：orderId、pin、orgId、`giftCardAmount=order.totalAmount`、`rfType=301`、`rfId="301_"+orderId`。[core L139-148]
   - `giftCardList`：每张卡 → `ParamGiftCard`(giftCardId/key/`amount=discountTotal`/type/`checkOrder=discountOrder`)。[core L156-167]
   - `productInfos`：商品列表。
4. 调用礼品卡订单服务 `giftCardOrderServiceRpc.doBatchSubmitMix(batchSubmitMixParam)`。[core L73]
5. 结果聚合：`serviceResult.isFlag()` 为 true → `buildSuccess`；否则 `buildFailure(code, message)`。[core L78-82]
6. 异常：记录日志 + UMP 错误埋点 + **向上抛出**（被上层 AbstractApiService 捕获转失败结果）。[core L84-88]

> 关键：批量核销的核销动作完全委托给礼品卡订单服务 `doBatchSubmitMix`，卡中台只做参数组装与成败透传，不在本地做本金/赠金分账。[core:代码分析 BatchUseGiftCardStrategy.java doBusiness L62-93]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#3. 批量核销主流程（BatchUseGiftCardStrategy）` |
