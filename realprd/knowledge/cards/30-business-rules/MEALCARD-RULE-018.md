---
schema_version: 1
id: MEALCARD-RULE-018
type: business-rule
title: meal-card · 超级月卡代我充推档逻辑
domain: meal-card
tags:
- 超级月卡代我充推档逻辑
- meal-card
- meal-card:超级月卡代我充推档逻辑
summary: 超级月卡代我充推档逻辑 档位来源 ：不独立计算，复用品牌饭卡激励系统配置的充值档位中标记 supportMonthlyCard=true 的档位 [来源:代码分析 + PM确认 2026-06-12] 档位选取 ：按待支付金额向上取第一个档位（≥待支付金额的最近档），与E卡固定档位选取逻辑一致
  [来源:PM确认 20…
confidence: tentative
source_refs:
- knowledge/product-facts/meal-card.md#超级月卡代我充推档逻辑
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:超级月卡代我充推档逻辑
  legacy_type: section
  legacy_path: product-facts/meal-card.md
  legacy_line: 84
  legacy_end_line: 105
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 超级月卡代我充推档逻辑
  conclusion: 超级月卡代我充推档逻辑 档位来源 ：不独立计算，复用品牌饭卡激励系统配置的充值档位中标记 supportMonthlyCard=true 的档位 [来源:代码分析 + PM确认 2026-06-12] 档位选取 ：按待支付金额向上取第一个档位（≥待支付金额的最近档），与E卡固定档位选取逻辑一致
    [来源:PM确认 20…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 超级月卡代我充推档逻辑

## 定义
超级月卡代我充推档逻辑 档位来源 ：不独立计算，复用品牌饭卡激励系统配置的充值档位中标记 supportMonthlyCard=true 的档位 [来源:代码分析 + PM确认 2026-06-12] 档位选取 ：按待支付金额向上取第一个档位（≥待支付金额的最近档），与E卡固定档位选取逻辑一致 [来源:PM确认 20…

## 结构
#### 超级月卡代我充推档逻辑

**档位来源**：不独立计算，复用品牌饭卡激励系统配置的充值档位中标记 `supportMonthlyCard=true` 的档位 [来源:代码分析 + PM确认 2026-06-12]

**档位选取**：按待支付金额向上取第一个档位（≥待支付金额的最近档），与E卡固定档位选取逻辑一致 [来源:PM确认 2026-06-12]

**完整决策流程** [来源:代码分析 + PM确认 2026-06-12]：

1. **并行查询**：①资产账系统获取月卡剩余次数 ②礼品卡系统查可用卡列表
2. **筛选月卡可用MID**：品牌饭卡 + memberSubBusinessType=月卡代我充（subType=2）
3. **查档位**：调激励系统，返回结果按type分流 — 普通购物卡档位 vs 月卡档位（`PropertyTypeEnum.MONTHLY_CARD`）
4. **逐卡判断是否需要即买即用**：
   - 余额 ≥ 待支付金额 → 直接扣余额，不需要即买即用
   - 余额 + 档位（本金+赠金）≥ 待支付金额 → 需要即买即用，取向上最近档
   - 都不够 → 不推
5. **月卡次数分配**：
   - 次数够 → 所有可用MID直接分配
   - 次数不够 → 按赠金抵扣金额降序排列，优先用剩余次数覆盖赠金收益高的卡
6. **互斥判断**：关联的直接充/代我充卡有余额时（配置开关控制），不推荐月卡即买即用

**月卡次数管理**：存在资产账系统，卡中台只查询和消耗，不管理次数生命周期 [来源:PM确认 2026-06-12]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/meal-card.md#超级月卡代我充推档逻辑` |
