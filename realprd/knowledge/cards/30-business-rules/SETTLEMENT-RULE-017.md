---
schema_version: 1
id: SETTLEMENT-RULE-017
type: business-rule
title: settlement · 17. 超市卡（CSK）仅赠金场景保留空…
domain: settlement
tags:
- '17.'
- 超市卡
- CSK
- 仅赠金场景保留空卡返回
- 2026-11
- 新增
- settlement
- settlement:17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增）
summary: 17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增） - 选卡余额过滤 hasValidBalance ：memberId 等于 CSK MEMBER ID ("7-9999900001") 时直接返回 true。代码注释："超市卡特殊
  查卡阶段返回赠金 勾卡阶段不返回赠金 所以仅赠金场景下也要返回…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 357
  legacy_end_line: 361
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增）
  conclusion: 17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增） - 选卡余额过滤 hasValidBalance ：memberId 等于 CSK MEMBER ID ("7-9999900001") 时直接返回
    true。代码注释："超市卡特殊 查卡阶段返回赠金 勾卡阶段不返回赠金 所以仅赠金场景下也要返回…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 17. 超市卡（CSK）仅赠金场景保留空…

## 定义
17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增） - 选卡余额过滤 hasValidBalance ：memberId 等于 CSK MEMBER ID ("7-9999900001") 时直接返回 true。代码注释："超市卡特殊 查卡阶段返回赠金 勾卡阶段不返回赠金 所以仅赠金场景下也要返回…

## 结构
#### 17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增）

- 选卡余额过滤 `hasValidBalance`：memberId 等于 `CSK_MEMBER_ID`("7-9999900001") 时直接返回 true。代码注释："超市卡特殊 查卡阶段返回赠金 勾卡阶段不返回赠金 所以仅赠金场景下也要返回空卡"。即超市卡主卡余额为 0 时不再因无余额被过滤，仍以空卡形式返回给调用方。[core:代码分析 2026-11 SelectGiftCardStrategy.java L1279-1283; Constants.java L100]
- CSK_MEMBER_ID 常量旧版已存在，本次新增的是其在选卡余额过滤中的使用。[core:代码分析 2026-11 diff 43de531→d64d594a]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增）` |
