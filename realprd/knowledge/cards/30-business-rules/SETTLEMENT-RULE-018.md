---
schema_version: 1
id: SETTLEMENT-RULE-018
type: business-rule
title: settlement · 18. 卡组分组判定与聚合规则（2026…
domain: settlement
tags:
- '18.'
- 卡组分组判定与聚合规则
- 2026-11
- 变更
- settlement
- settlement:18. 卡组分组判定与聚合规则（2026-11 变更）
summary: 18. 卡组分组判定与聚合规则（2026-11 变更） - 分组判定去场景标 ：checkNeedGroupCard 由"bizTags 含 CARD GROUP 场景标 且 cardGroupInfo.id 非空"改为仅"cardGroupInfo.id
  非空"——分组卡能力从场景白名单门控改为有卡组信息即分组。[…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#18. 卡组分组判定与聚合规则（2026-11 变更）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:18. 卡组分组判定与聚合规则（2026-11 变更）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 362
  legacy_end_line: 367
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 18. 卡组分组判定与聚合规则（2026-11 变更）
  conclusion: 18. 卡组分组判定与聚合规则（2026-11 变更） - 分组判定去场景标 ：checkNeedGroupCard 由"bizTags 含 CARD GROUP 场景标 且 cardGroupInfo.id 非空"改为仅"cardGroupInfo.id
    非空"——分组卡能力从场景白名单门控改为有卡组信息即分组。[…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 18. 卡组分组判定与聚合规则（2026…

## 定义
18. 卡组分组判定与聚合规则（2026-11 变更） - 分组判定去场景标 ：checkNeedGroupCard 由"bizTags 含 CARD GROUP 场景标 且 cardGroupInfo.id 非空"改为仅"cardGroupInfo.id 非空"——分组卡能力从场景白名单门控改为有卡组信息即分组。[…

## 结构
#### 18. 卡组分组判定与聚合规则（2026-11 变更）

- **分组判定去场景标**：checkNeedGroupCard 由"bizTags 含 CARD_GROUP 场景标 且 cardGroupInfo.id 非空"改为仅"cardGroupInfo.id 非空"——分组卡能力从场景白名单门控改为有卡组信息即分组。[core:代码分析 2026-11 AbstractGiftCardStrategy.java L1826-1831]
- **disableCode 聚合透传**：卡组聚合新增 disableCode，取最后一张非空卡的不可用原因（迭代中非空值覆盖）。[core:代码分析 2026-11 AbstractGiftCardStrategy.java L1715-1732]
- **soonExpireAmount 聚合规则**：由"更早过期卡覆盖金额"改为"更早过期时间的卡进来→金额清零为 BigDecimal.ZERO；过期时间（yyyy-MM-dd HH:mm:ss 格式化）相等的卡→金额累加 add"。净效果=更早卡到来时重置累计并以该卡金额为基数、同过期时间卡累加。BRD 涉及"即将过期金额"展示口径时此为现状事实。[core:代码分析 2026-11 AbstractGiftCardStrategy.java L1723-1734]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#18. 卡组分组判定与聚合规则（2026-11 变更）` |
