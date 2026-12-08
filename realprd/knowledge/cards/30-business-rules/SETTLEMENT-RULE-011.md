---
schema_version: 1
id: SETTLEMENT-RULE-011
type: business-rule
title: settlement · 10. 交易类型枚举（Transacti…
domain: settlement
tags:
- '10.'
- 交易类型枚举
- TransactionTypeEnum
- settlement
- settlement:10. 交易类型枚举（TransactionTypeEnum）
summary: 10. 交易类型枚举（TransactionTypeEnum） 核销/退款相关关键类型（code, type, name）：[core:代码分析 TransactionTypeEnum.java] 维度 code 名称 fundsType
  / group ------ ------ ------ ------ 本金消…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#10. 交易类型枚举（TransactionTypeEnum）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:10. 交易类型枚举（TransactionTypeEnum）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 268
  legacy_end_line: 290
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 10. 交易类型枚举（TransactionTypeEnum）
  conclusion: 10. 交易类型枚举（TransactionTypeEnum） 核销/退款相关关键类型（code, type, name）：[core:代码分析 TransactionTypeEnum.java] 维度 code 名称
    fundsType / group ------ ------ ------ ------ 本金消…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 10. 交易类型枚举（Transacti…

## 定义
10. 交易类型枚举（TransactionTypeEnum） 核销/退款相关关键类型（code, type, name）：[core:代码分析 TransactionTypeEnum.java] 维度 code 名称 fundsType / group ------ ------ ------ ------ 本金消…

## 结构
#### 10. 交易类型枚举（TransactionTypeEnum）

核销/退款相关关键类型（code, type, name）：[core:代码分析 TransactionTypeEnum.java]

| 维度 | code | 名称 | fundsType / group |
|------|------|------|------|
| 本金消费 | 200 | 礼品卡消费(giftCardRecharge) | 本金购物卡 / group=2 |
| 本金退款 | 201 | 礼品卡消费退款(giftCardRefund) | 本金购物卡 / group=2 |
| 赠金消费 | 200 | 礼品卡赠金消费 | 赠金购物卡 / group=2 |
| 赠金退款 | 201 | 礼品卡赠金消费退款 | 赠金购物卡 / group=2 |
| 赠金消费回滚 | 203 | 礼品卡赠金消费回滚 | 赠金购物卡 / group=2 |
| 赠金核销 | 208 | 礼品卡赠金核销 | 赠金购物卡 / group=1 |
| 赠金冲正 | 209 | 礼品卡赠金冲正 | 赠金购物卡 / group=1 |
| 赠金冻结使用 | 212 | 礼品卡赠金冻结使用 | 赠金购物卡 / group=2 |
| 赠金冻结返还 | 213 | 礼品卡赠金冻结返还 | 赠金购物卡 / group=2 |
| 红包消费 | 301 | 红包消费(HongBaoConsume) | — |
| 退款赠卡 | 1001 | 购物卡退款赠卡 | 本金购物卡 / group=1 |

- 枚举键由 `(code + fundsType + transactionGroup)` 三元组定位，单 code 在不同资金类型/分组下含义不同（如 code=200 既是本金消费也是赠金消费）。`getByBonusSendOperateType` 按 (bonusSendType, operateType, fundsType) 反查赠金类型。[core L180-223]
- 资金类型 `FundsTypeEnum`：本金(PRINCINPAL_SHOPPING_CARD)、赠金(CASH_GIFT_SHOPPING_CARD)；transactionGroup："1"=充值类、"2"=消费类。[core L16-108]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#10. 交易类型枚举（TransactionTypeEnum）` |
