---
schema_version: 1
id: RECOMMENDATION-RULE-009
type: business-rule
title: recommendation · E卡推档位枚举（Recharge…
domain: recommendation
tags:
- E卡推档位枚举
- RechargeActivityTypeEnum
- 新增
- recommendation
- recommendation:E卡推档位枚举（RechargeActivityTypeEnum）新增
summary: E卡推档位枚举（RechargeActivityTypeEnum）新增 枚举名 code positionCode（激励入参） actCode cardType 说明 -------- ------ ----------------------
  --------- --------- ------ ECARD NOR…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#E卡推档位枚举（RechargeActivityTypeEnum）新增
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:E卡推档位枚举（RechargeActivityTypeEnum）新增
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 151
  legacy_end_line: 162
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: E卡推档位枚举（RechargeActivityTypeEnum）新增
  conclusion: E卡推档位枚举（RechargeActivityTypeEnum）新增 枚举名 code positionCode（激励入参） actCode cardType 说明 -------- ------ ----------------------
    --------- --------- ------ ECARD NOR…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · E卡推档位枚举（Recharge…

## 定义
E卡推档位枚举（RechargeActivityTypeEnum）新增 枚举名 code positionCode（激励入参） actCode cardType 说明 -------- ------ ---------------------- --------- --------- ------ ECARD NOR…

## 结构
#### E卡推档位枚举（RechargeActivityTypeEnum）新增

| 枚举名 | code | positionCode（激励入参） | actCode | cardType | 说明 |
|--------|------|----------------------|---------|---------|------|
| `ECARD_NORMAL_RECHARGE` | ecardNormalRecharge | 32 | null | "3" | E卡即买即用（原有） |
| `ECARD_NORMAL_RECHARGE_FOR_CART` | ecardNormalRechargeForCart | **4** | 1 | "3" | E卡购物车推荐（新增 2026-05） |

- 两个枚举均调用 `QueryGiftCardPromotionInfoStrategy` → `myGiftCardServiceRpc.queryGiftCardPromotionInfo`，传 `promotionType=positionCode`
- 礼品卡系统侧 `promotionType=32` 和 `promotionType=4` 是两个独立促销 position，但 RPC 层处理结果走同一 `buildEJmjyGiveInfo` 路径

[core:代码分析 RechargeActivityTypeEnum.java#336, QueryGiftCardPromotionInfoStrategy.java#97, MyGiftCardServiceRpcImpl.java#1105]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#E卡推档位枚举（RechargeActivityTypeEnum）新增` |
