---
schema_version: 1
id: SETTLEMENT-RULE-019
type: business-rule
title: settlement · 19. 卡出参服务费字段（2026-11…
domain: settlement
tags:
- '19.'
- 卡出参服务费字段
- 2026-11
- 新增
- settlement
- settlement:19. 卡出参服务费字段（2026-11 新增）
summary: 19. 卡出参服务费字段（2026-11 新增） - VirtualCardVO 新增 toCDiscountServiceFeeAmount （"折扣服务费金额（C承担）"）与 discountServiceFeeAmountPayer
  （"服务费承担方"）；AbstractGiftCardStrategy 在可用…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#19. 卡出参服务费字段（2026-11 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:19. 卡出参服务费字段（2026-11 新增）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 368
  legacy_end_line: 371
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 19. 卡出参服务费字段（2026-11 新增）
  conclusion: 19. 卡出参服务费字段（2026-11 新增） - VirtualCardVO 新增 toCDiscountServiceFeeAmount （"折扣服务费金额（C承担）"）与 discountServiceFeeAmountPayer
    （"服务费承担方"）；AbstractGiftCardStrategy 在可用…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 19. 卡出参服务费字段（2026-11…

## 定义
19. 卡出参服务费字段（2026-11 新增） - VirtualCardVO 新增 toCDiscountServiceFeeAmount （"折扣服务费金额（C承担）"）与 discountServiceFeeAmountPayer （"服务费承担方"）；AbstractGiftCardStrategy 在可用…

## 结构
#### 19. 卡出参服务费字段（2026-11 新增）

- VirtualCardVO 新增 `toCDiscountServiceFeeAmount`（"折扣服务费金额（C承担）"）与 `discountServiceFeeAmountPayer`（"服务费承担方"）；AbstractGiftCardStrategy 在可用卡分支从礼品卡下游结果同名透传。[core:代码分析 2026-11 VirtualCardVO.java L196-204; AbstractGiftCardStrategy.java L329-330]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#19. 卡出参服务费字段（2026-11 新增）` |
