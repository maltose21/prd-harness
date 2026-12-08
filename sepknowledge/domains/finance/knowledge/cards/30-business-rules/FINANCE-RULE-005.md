---
schema_version: 1
id: FINANCE-RULE-005
type: business-rule
title: SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELL…
domain: finance
tags:
- SKU
- 京东商品
- 自定义商品
- CUSTOM
- 商羚商品
- SELLING
- finance
- ExchangeWareTypeEnum.canCancelExchange=CAN_CANCEL
summary: SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELLING SKU)、伊藤商品(GIFT)、积理商品(JILI SKU) 可取消
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#商品取消规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-R010
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeWareTypeEnum.canCancelExchange=CAN_CANCEL
  rule_type: rule
  trigger: 商品取消规则
  conclusion: SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELLING SKU)、伊藤商品(GIFT)、积理商品(JILI SKU) 可取消
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELL…

## 定义
SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELLING SKU)、伊藤商品(GIFT)、积理商品(JILI SKU) 可取消

## 结构
| R010 | SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELLING_SKU)、伊藤商品(GIFT)、积理商品(JILI_SKU) 可取消 | [from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange=CAN_CANCEL | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#商品取消规则` |
