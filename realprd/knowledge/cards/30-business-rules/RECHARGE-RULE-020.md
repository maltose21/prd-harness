---
schema_version: 1
id: RECHARGE-RULE-020
type: business-rule
title: recharge · 充值方式 × 卡类型矩阵（部分）
domain: recharge
tags:
- 充值方式
- ×
- 卡类型矩阵
- 部分
- recharge
- recharge:充值方式 × 卡类型矩阵（部分）
summary: 充值方式 × 卡类型矩阵（部分） 卡类型 普通充值 送礼 转赠 膨胀金转充 信用充 周期充 -------- --------- ------ ------ ---------- ------- ------- 超市卡 ✓(V2)
  ✓(V2) — — — — 时尚卡 ✓ ✓(V2) ✓(转时尚卡) ✓ — — 外卖卡…
confidence: tentative
source_refs:
- knowledge/product-facts/recharge.md#充值方式 × 卡类型矩阵（部分）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:充值方式 × 卡类型矩阵（部分）
  legacy_type: section
  legacy_path: product-facts/recharge.md
  legacy_line: 55
  legacy_end_line: 69
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 充值方式 × 卡类型矩阵（部分）
  conclusion: 充值方式 × 卡类型矩阵（部分） 卡类型 普通充值 送礼 转赠 膨胀金转充 信用充 周期充 -------- --------- ------ ------ ---------- ------- ------- 超市卡
    ✓(V2) ✓(V2) — — — — 时尚卡 ✓ ✓(V2) ✓(转时尚卡) ✓ — — 外卖卡…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 充值方式 × 卡类型矩阵（部分）

## 定义
充值方式 × 卡类型矩阵（部分） 卡类型 普通充值 送礼 转赠 膨胀金转充 信用充 周期充 -------- --------- ------ ------ ---------- ------- ------- 超市卡 ✓(V2) ✓(V2) — — — — 时尚卡 ✓ ✓(V2) ✓(转时尚卡) ✓ — — 外卖卡…

## 结构
#### 充值方式 × 卡类型矩阵（部分）

| 卡类型 | 普通充值 | 送礼 | 转赠 | 膨胀金转充 | 信用充 | 周期充 |
|--------|---------|------|------|----------|-------|-------|
| 超市卡 | ✓(V2) | ✓(V2) | — | — | — | — |
| 时尚卡 | ✓ | ✓(V2) | ✓(转时尚卡) | ✓ | — | — |
| 外卖卡 | ✓ | ✓ | ✓ | — | — | ✓ |
| 健康卡 | ✓ | ✓ | — | ✓ | — | — |
| 家装卡 | ✓ | ✓ | — | ✓ | — | — |
| 图书卡 | ✓ | ✓ | — | ✓ | — | — |
| 外卖品牌卡 | ✓ | ✓ | ✓ | — | ✓ | — |
| 健康品牌卡 | ✓ | ✓ | — | — | — | — |
| E卡 | ✓(即买即用) | — | — | — | — | — |
| 月卡 | ✓ | — | — | — | — | — |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recharge.md#充值方式 × 卡类型矩阵（部分）` |
