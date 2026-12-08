---
schema_version: 1
id: SHOPDISPLAY-RULE-011
type: business-rule
title: shop-display · 11. 排序 / 置顶规则
domain: shop-display
tags:
- '11.'
- 排序
- 置顶规则
- shop-display
- shop-display:11. 排序 / 置顶规则
summary: 11. 排序 / 置顶规则 ShopCradTopIdEnum（购物卡置顶 id） [core:代码分析 ShopCradTopIdEnum.java 9-12] 枚举 id 含义 ------ ---- ---- EXPANSION
  expansionTopId 膨胀金置顶 ID TOP MID topMember…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#11. 排序 / 置顶规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:11. 排序 / 置顶规则
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 283
  legacy_end_line: 302
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 11. 排序 / 置顶规则
  conclusion: 11. 排序 / 置顶规则 ShopCradTopIdEnum（购物卡置顶 id） [core:代码分析 ShopCradTopIdEnum.java 9-12] 枚举 id 含义 ------ ---- ----
    EXPANSION expansionTopId 膨胀金置顶 ID TOP MID topMember…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 11. 排序 / 置顶规则

## 定义
11. 排序 / 置顶规则 ShopCradTopIdEnum（购物卡置顶 id） [core:代码分析 ShopCradTopIdEnum.java 9-12] 枚举 id 含义 ------ ---- ---- EXPANSION expansionTopId 膨胀金置顶 ID TOP MID topMember…

## 结构
#### 11. 排序 / 置顶规则

##### ShopCradTopIdEnum（购物卡置顶 id）
[core:代码分析 ShopCradTopIdEnum.java 9-12]

| 枚举 | id | 含义 |
|------|----|----|
| EXPANSION | expansionTopId | 膨胀金置顶 ID |
| TOP_MID | topMemberId | memberId 置顶 |

##### 置顶逻辑（topGiftCard）
[core:代码分析 QueryGiftCardForPageStrategy.java topGiftCard/387-418]
- 作用域：**分页列表查询**（QueryGiftCardForPageStrategy），非按卡 ID 详情查询
- 入参 extMap 携带 `expansionTopId` 时：把 activityId 匹配的膨胀金 PropertyVO 从原位移除并插到列表首位（index 0），同时回填到结果 extMap
- 入参 extMap 携带 `topMemberId` 时：把 memberId 匹配的 PropertyVO 移到列表首位，同时回填到结果 extMap
- 两个置顶可叠加，后执行的 topMemberId 最终在更前（每次都插 index 0）
- 未传置顶 id 时按底层返回的原始顺序，不重排

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#11. 排序 / 置顶规则` |
