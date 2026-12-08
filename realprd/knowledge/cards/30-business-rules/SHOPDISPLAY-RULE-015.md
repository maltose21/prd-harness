---
schema_version: 1
id: SHOPDISPLAY-RULE-015
type: business-rule
title: shop-display · 15. 商详按卡 ID 查 vs "…
domain: shop-display
tags:
- '15.'
- 商详按卡
- ID
- 查
- vs
- '"我的卡"列表查'
- 区别
- shop-display
summary: 15. 商详按卡 ID 查 vs "我的卡"列表查 区别 维度 按卡 ID 查详情 (QueryGiftCardBaseInfoByIdStrategy) 资产列表查 (QueryGiftCardForPageStrategy)
  资产汇总查 (QueryGiftCardBaseInfoStrategy) ------…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#15. 商详按卡 ID 查 vs "我的卡"列表查 区别
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:15. 商详按卡 ID 查 vs "我的卡"列表查 区别
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 387
  legacy_end_line: 399
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 15. 商详按卡 ID 查 vs "我的卡"列表查 区别
  conclusion: 15. 商详按卡 ID 查 vs "我的卡"列表查 区别 维度 按卡 ID 查详情 (QueryGiftCardBaseInfoByIdStrategy) 资产列表查 (QueryGiftCardForPageStrategy)
    资产汇总查 (QueryGiftCardBaseInfoStrategy) ------…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 15. 商详按卡 ID 查 vs "…

## 定义
15. 商详按卡 ID 查 vs "我的卡"列表查 区别 维度 按卡 ID 查详情 (QueryGiftCardBaseInfoByIdStrategy) 资产列表查 (QueryGiftCardForPageStrategy) 资产汇总查 (QueryGiftCardBaseInfoStrategy) ------…

## 结构
#### 15. 商详按卡 ID 查 vs "我的卡"列表查 区别

| 维度 | 按卡 ID 查详情 (QueryGiftCardBaseInfoByIdStrategy) | 资产列表查 (QueryGiftCardForPageStrategy) | 资产汇总查 (QueryGiftCardBaseInfoStrategy) |
|------|------|------|------|
| 入口 | queryPropertyDetailById | queryVirtualCardForPage | queryVirtualCardBaseInfo |
| 粒度 | 单卡/指定卡集合的余额+明细+扩展 | 多卡分页列表 | 数量+总余额聚合 |
| 出参 | PropertyDetailResultVO（property + 明细 + extMap） | PageResult\<PropertyVO\> | List\<PropertyGroupVO\> |
| 明细 | 返回交易流水（可本赠混排） | 不返回明细 | 不返回明细 |
| 置顶/排序 | 无 | 有（ShopCradTopIdEnum 膨胀金/memberId 置顶） | 无 |
| 分页 | 明细分页 | 卡列表分页 | 无 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#15. 商详按卡 ID 查 vs "我的卡"列表查 区别` |
