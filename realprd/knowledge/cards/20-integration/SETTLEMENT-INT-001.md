---
schema_version: 1
id: SETTLEMENT-INT-001
type: integration
title: settlement · 11. RPC 依赖
domain: settlement
tags:
- '11.'
- RPC
- 依赖
- settlement
- settlement:11. RPC 依赖
summary: 11. RPC 依赖 依赖服务 用途 注入名/接口 --------- ------ ------------ 礼品卡订单服务 提单核销/回滚（本金，混合结算） giftCardOrderServiceRpc (doSubmitMix/doBatchSubmitMix/unDoSubmit/unDoBatchSubm…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#11. RPC 依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: settlement:11. RPC 依赖
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 291
  legacy_end_line: 308
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# settlement · 11. RPC 依赖

## 定义
11. RPC 依赖 依赖服务 用途 注入名/接口 --------- ------ ------------ 礼品卡订单服务 提单核销/回滚（本金，混合结算） giftCardOrderServiceRpc (doSubmitMix/doBatchSubmitMix/unDoSubmit/unDoBatchSubm…

## 结构
#### 11. RPC 依赖

| 依赖服务 | 用途 | 注入名/接口 |
|---------|------|------------|
| 礼品卡订单服务 | 提单核销/回滚（本金，混合结算） | `giftCardOrderServiceRpc`(doSubmitMix/doBatchSubmitMix/unDoSubmit/unDoBatchSubmitOrder/doSubmitOrderNewYHD) |
| 礼品卡服务 | 查卡/勾卡试算 | `giftCardServiceRpc`(getAllCardsByPinMixLimitPage/getCardsForOrderMixCheck) |
| 红包交易服务 | 赠金勾选/使用/回滚/试算/按订单回滚 | `hongBaoTradeService`(selectHongBao/useHongBao/rollbackHongBao/batchSelectHongBao/rollbackForOrder→rollbackHongBaoForUseFail) |
| 红包核销服务 | 红包核销/冲正/查询 | `hongBaoConsumeService`(consumeHongBao/correctHongBao/queryConsumeHongBao) |
| 红包发放服务 | 即买即用红包发放/批量回滚/按订单回滚 | `hongBaoSendService`(batchSendHongBao/batchRollbackHongBao/rollbackForOrder→batchRollbackHongBaoForUseFail，rollbackType=0) |
| 我的红包查询 | 查可用赠金 | `myHongBaoQueryService`(getUsableHongBaoList) |
| 资产账户服务 | 月卡资产消费/冲正 | `assetAccountServiceRpc`(accConsume/accChargeConsume/accReverse) |
| 资产实体服务 | 月卡账户查询 | `assetEntityServiceRpc`(queryAssetEntity) |
| 礼品卡促销服务 | 促销 token 预占/回滚 | `myGiftCardServiceRpc`(consumePromotionToken/rollbackPromotionToken) |

[core:代码分析 UseGiftCardStrategy.java/SelectGiftCardStrategy.java/RollbackCardGCAServiceImpl.java @Resource 注入; AbstractGiftCardStrategy.java L74-90]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#11. RPC 依赖` |
