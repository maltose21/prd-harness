---
schema_version: 1
id: FINANCE-RULE-572
type: business-rule
title: system-overview · 一句话定位
domain: finance
tags:
- system-overview
- 一句话定位
- finance
- finance:system-overview.md#一句话定位
summary: 一句话定位
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#一句话定位
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#一句话定位
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 7
  legacy_end_line: 12
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一句话定位
  conclusion: 一句话定位
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 一句话定位

## 定义
一句话定位

## 结构
#### 一句话定位

积分商城是一个面向京东体系内各业务线的通用积分兑换平台，用户使用各类积分兑换商品（实物/虚拟/优惠券/权益等），支持多商铺、多活动、多商品类型。

它是京东**京豆/积分生态**的一部分：用户兑换时扣减的积分/京豆，最终落到京豆余额账本（jingbean-core [arch:jingbean-core]，经对外门面 jifen-soa [arch:jifen-soa]）——积分商城自身只是这条账本的调用方，不持有用户余额。[from:代码]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#一句话定位` |
