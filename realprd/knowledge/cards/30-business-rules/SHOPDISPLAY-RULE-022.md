---
schema_version: 1
id: SHOPDISPLAY-RULE-022
type: business-rule
title: shop-display · 历史坑与已排除方案
domain: shop-display
tags:
- 历史坑与已排除方案
- shop-display
- shop-display:历史坑与已排除方案
summary: 历史坑与已排除方案 - ❌ 曾通过智铺配置 MID：0630 版本切换为卡中台自查，一刀切不保留旧逻辑 - ❌ 曾考虑异常时返回空/0（静默降级）：被否决，前端无法区分"真的没卡"和"系统挂了" - ❌ 曾考虑只返回余额 0的卡：被否决，中台不做业务过滤
  - ❌ 曾考虑由卡中台判断活动时间范围：被否决，活动规则复杂应…
confidence: tentative
source_refs:
- knowledge/product-facts/shop-display.md#历史坑与已排除方案
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:历史坑与已排除方案
  legacy_type: section
  legacy_path: product-facts/shop-display.md
  legacy_line: 66
  legacy_end_line: 74
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 历史坑与已排除方案
  conclusion: 历史坑与已排除方案 - ❌ 曾通过智铺配置 MID：0630 版本切换为卡中台自查，一刀切不保留旧逻辑 - ❌ 曾考虑异常时返回空/0（静默降级）：被否决，前端无法区分"真的没卡"和"系统挂了" - ❌ 曾考虑只返回余额
    0的卡：被否决，中台不做业务过滤 - ❌ 曾考虑由卡中台判断活动时间范围：被否决，活动规则复杂应…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 历史坑与已排除方案

## 定义
历史坑与已排除方案 - ❌ 曾通过智铺配置 MID：0630 版本切换为卡中台自查，一刀切不保留旧逻辑 - ❌ 曾考虑异常时返回空/0（静默降级）：被否决，前端无法区分"真的没卡"和"系统挂了" - ❌ 曾考虑只返回余额 0的卡：被否决，中台不做业务过滤 - ❌ 曾考虑由卡中台判断活动时间范围：被否决，活动规则复杂应…

## 结构
#### 历史坑与已排除方案

- ❌ 曾通过智铺配置 MID：0630 版本切换为卡中台自查，一刀切不保留旧逻辑
- ❌ 曾考虑异常时返回空/0（静默降级）：被否决，前端无法区分"真的没卡"和"系统挂了"
- ❌ 曾考虑只返回余额>0的卡：被否决，中台不做业务过滤
- ❌ 曾考虑由卡中台判断活动时间范围：被否决，活动规则复杂应信任激励系统
- ⚠️ 直播间 QPS 9000，串行调用链路可能带来延迟（已标记待产研讨论）
- ⚠️ "活动ID最大=最新"有隐含假设：活动ID是递增的

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/shop-display.md#历史坑与已排除方案` |
