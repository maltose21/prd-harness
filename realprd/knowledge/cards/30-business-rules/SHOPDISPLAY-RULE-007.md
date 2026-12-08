---
schema_version: 1
id: SHOPDISPLAY-RULE-007
type: business-rule
title: shop-display · 7. 扩展信息查询（queryExp…
domain: shop-display
tags:
- '7.'
- 扩展信息查询
- queryExpInfoById
- shop-display
- shop-display:7. 扩展信息查询（queryExpInfoById）
summary: 7. 扩展信息查询（queryExpInfoById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryExpInfoById/1065-1081] - 查询项须含
  EXP INFO，否则返回空成功 - 调 queryCardDetailById (EXP…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#7. 扩展信息查询（queryExpInfoById）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:7. 扩展信息查询（queryExpInfoById）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 183
  legacy_end_line: 190
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 7. 扩展信息查询（queryExpInfoById）
  conclusion: 7. 扩展信息查询（queryExpInfoById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryExpInfoById/1065-1081] -
    查询项须含 EXP INFO，否则返回空成功 - 调 queryCardDetailById (EXP…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 7. 扩展信息查询（queryExp…

## 定义
7. 扩展信息查询（queryExpInfoById） [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryExpInfoById/1065-1081] - 查询项须含 EXP INFO，否则返回空成功 - 调 queryCardDetailById (EXP…

## 结构
#### 7. 扩展信息查询（queryExpInfoById）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryExpInfoById/1065-1081]
- 查询项须含 EXP_INFO，否则返回空成功
- 调 `queryCardDetailById`(EXP_INFO) 取卡的 extMap（注释明确：卡底图、品牌等），放入出参 extMap

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#7. 扩展信息查询（queryExpInfoById）` |
