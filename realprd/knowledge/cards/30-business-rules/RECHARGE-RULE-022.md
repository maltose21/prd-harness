---
schema_version: 1
id: RECHARGE-RULE-022
type: business-rule
title: recharge · 历史坑与已排除方案
domain: recharge
tags:
- 历史坑与已排除方案
- recharge
- recharge:历史坑与已排除方案
summary: 历史坑与已排除方案 - ⚠️ 幂等性是核心关注点：重复请求不能导致重复扣款 - ⚠️ 预占和下单不是原子操作：预占成功但下单失败需要回滚预占 - ⚠️ 转赠场景红包核销和礼品卡下单不是原子操作，需要补偿机制 - ⚠️ 充值活动类型（40+种）每种支持的操作集合不同，新增组合时容易遗漏
  - ❌ 曾考虑统一所有卡类型的充…
confidence: tentative
source_refs:
- knowledge/product-facts/recharge.md#历史坑与已排除方案
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:历史坑与已排除方案
  legacy_type: section
  legacy_path: product-facts/recharge.md
  legacy_line: 96
  legacy_end_line: 103
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 历史坑与已排除方案
  conclusion: 历史坑与已排除方案 - ⚠️ 幂等性是核心关注点：重复请求不能导致重复扣款 - ⚠️ 预占和下单不是原子操作：预占成功但下单失败需要回滚预占 - ⚠️ 转赠场景红包核销和礼品卡下单不是原子操作，需要补偿机制 - ⚠️
    充值活动类型（40+种）每种支持的操作集合不同，新增组合时容易遗漏 - ❌ 曾考虑统一所有卡类型的充…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 历史坑与已排除方案

## 定义
历史坑与已排除方案 - ⚠️ 幂等性是核心关注点：重复请求不能导致重复扣款 - ⚠️ 预占和下单不是原子操作：预占成功但下单失败需要回滚预占 - ⚠️ 转赠场景红包核销和礼品卡下单不是原子操作，需要补偿机制 - ⚠️ 充值活动类型（40+种）每种支持的操作集合不同，新增组合时容易遗漏 - ❌ 曾考虑统一所有卡类型的充…

## 结构
#### 历史坑与已排除方案

- ⚠️ 幂等性是核心关注点：重复请求不能导致重复扣款
- ⚠️ 预占和下单不是原子操作：预占成功但下单失败需要回滚预占
- ⚠️ 转赠场景红包核销和礼品卡下单不是原子操作，需要补偿机制
- ⚠️ 充值活动类型（40+种）每种支持的操作集合不同，新增组合时容易遗漏
- ❌ 曾考虑统一所有卡类型的充值流程：不可行，不同卡类型的操作集合和外部系统调用差异太大

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recharge.md#历史坑与已排除方案` |
