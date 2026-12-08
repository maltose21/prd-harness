---
schema_version: 1
id: SETTLEMENT-RULE-003
type: business-rule
title: settlement · 2. 卡类型策略分发
domain: settlement
tags:
- '2.'
- 卡类型策略分发
- settlement
- settlement:2. 卡类型策略分发
summary: 2. 卡类型策略分发 - 批量核销/批量回滚：硬编码只支持礼品卡 。服务内固定 strategyName = getStrategyName(Constants.GIFT CARD, method) ，不按卡类型动态路由。[core:代码分析
  BatchUseVirtualCardService.java L49 "…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#2. 卡类型策略分发
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:2. 卡类型策略分发
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 81
  legacy_end_line: 89
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2. 卡类型策略分发
  conclusion: 2. 卡类型策略分发 - 批量核销/批量回滚：硬编码只支持礼品卡 。服务内固定 strategyName = getStrategyName(Constants.GIFT CARD, method) ，不按卡类型动态路由。[core:代码分析
    BatchUseVirtualCardService.java L49 "…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 2. 卡类型策略分发

## 定义
2. 卡类型策略分发 - 批量核销/批量回滚：硬编码只支持礼品卡 。服务内固定 strategyName = getStrategyName(Constants.GIFT CARD, method) ，不按卡类型动态路由。[core:代码分析 BatchUseVirtualCardService.java L49 "…

## 结构
#### 2. 卡类型策略分发

- **批量核销/批量回滚：硬编码只支持礼品卡**。服务内固定 `strategyName = getStrategyName(Constants.GIFT_CARD, method)`，不按卡类型动态路由。[core:代码分析 BatchUseVirtualCardService.java L49 "批量使用仅支持礼品卡"; BatchRollbackVirtualCardService.java L47]
- **单卡核销/选卡：按卡密 key 前缀分组路由**。`key` 以 `"BRAND"`(`BRAND_CARD_NO_PREFIX`) 开头 → 品牌卡策略(`brandCard`)，否则 → 礼品卡策略(`giftCard`)。同一请求可含多组，分别执行。[core:代码分析 UseVirtualCardService.java doBusiness L93-98; SelectVirtualCardService.java L55-60]
- 策略名常量：批量核销 `giftCard_batchUseVirtualCardStrategy`、批量回滚 `giftCard_batchRollbackVirtualCardStrategy`、单卡核销 `giftCard_useVirtualCardStrategy`。[core:代码分析 MethodConstants.java L136/146/156]
- 策略可降级：`checkStrategy()` 校验策略存在且未降级（`degradation()` 由 `metaData.mixGiftCardDegradation()` 控制），降级时批量场景直接返回 `finish=true`（视为成功跳过）。[core:代码分析 AbstractApiService.java checkStrategy L133-148; AbstractGiftCardStrategy.java degradation L268]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#2. 卡类型策略分发` |
