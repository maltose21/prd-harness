---
schema_version: 1
id: SHOPDISPLAY-RULE-020
type: business-rule
title: shop-display · 业务流程
domain: shop-display
tags:
- 业务流程
- shop-display
- shop-display:业务流程
summary: 业务流程 余额查询 ：前端传入 pin+venderId → 调礼品卡系统获取卡列表和本金 → 调红包系统获取赠金和过期时间 → 组装返回 入会活动判断 ：前端传入 venderId → 查该商家下所有购物卡 → 逐张判断是否需入会
  → 过滤出需入会的卡 → 调激励系统查是否有进行中活动 → 返回结果 多卡选优 ：多…
confidence: tentative
source_refs:
- knowledge/product-facts/shop-display.md#业务流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:业务流程
  legacy_type: section
  legacy_path: product-facts/shop-display.md
  legacy_line: 26
  legacy_end_line: 39
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务流程
  conclusion: 业务流程 余额查询 ：前端传入 pin+venderId → 调礼品卡系统获取卡列表和本金 → 调红包系统获取赠金和过期时间 → 组装返回 入会活动判断 ：前端传入 venderId → 查该商家下所有购物卡 → 逐张判断是否需入会
    → 过滤出需入会的卡 → 调激励系统查是否有进行中活动 → 返回结果 多卡选优 ：多…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 业务流程

## 定义
业务流程 余额查询 ：前端传入 pin+venderId → 调礼品卡系统获取卡列表和本金 → 调红包系统获取赠金和过期时间 → 组装返回 入会活动判断 ：前端传入 venderId → 查该商家下所有购物卡 → 逐张判断是否需入会 → 过滤出需入会的卡 → 调激励系统查是否有进行中活动 → 返回结果 多卡选优 ：多…

## 结构
#### 业务流程

**余额查询**：前端传入 pin+venderId → 调礼品卡系统获取卡列表和本金 → 调红包系统获取赠金和过期时间 → 组装返回

**入会活动判断**：前端传入 venderId → 查该商家下所有购物卡 → 逐张判断是否需入会 → 过滤出需入会的卡 → 调激励系统查是否有进行中活动 → 返回结果

**多卡选优**：多张需入会+有活动的卡 → 排除全档位赠金=0的卡 → 取第一档位赠金/本金比例最高的 → 相同取活动ID最大 → 返回最优卡

**异常分支**：
- 礼品卡/红包系统异常 → 返回错误状态
- 商家下无卡 → 返回空列表，总余额0
- 无需入会的卡 → 返回"不存在"
- 需入会的卡都没有活动 → 返回"不存在"

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/shop-display.md#业务流程` |
