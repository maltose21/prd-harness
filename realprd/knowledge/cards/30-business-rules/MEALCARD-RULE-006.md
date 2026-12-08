---
schema_version: 1
id: MEALCARD-RULE-006
type: business-rule
title: meal-card · 5. MonthlyCardHelper…
domain: meal-card
tags:
- '5.'
- MonthlyCardHelper
- 核心方法
- meal-card
- meal-card:5. MonthlyCardHelper 核心方法
summary: 5. MonthlyCardHelper 核心方法 [core:代码分析 MonthlyCardHelper.java 行13-44] 方法 逻辑 行号 ------ ------ ------ isMonthlyCard(VirtualCardVO)
  判定虚拟卡是否月卡： memberBusinessType=="…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#5. MonthlyCardHelper 核心方法
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:5. MonthlyCardHelper 核心方法
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 395
  legacy_end_line: 406
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. MonthlyCardHelper 核心方法
  conclusion: 5. MonthlyCardHelper 核心方法 [core:代码分析 MonthlyCardHelper.java 行13-44] 方法 逻辑 行号 ------ ------ ------ isMonthlyCard(VirtualCardVO)
    判定虚拟卡是否月卡： memberBusinessType=="…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 5. MonthlyCardHelper…

## 定义
5. MonthlyCardHelper 核心方法 [core:代码分析 MonthlyCardHelper.java 行13-44] 方法 逻辑 行号 ------ ------ ------ isMonthlyCard(VirtualCardVO) 判定虚拟卡是否月卡： memberBusinessType=="…

## 结构
#### 5. MonthlyCardHelper 核心方法

[core:代码分析 MonthlyCardHelper.java 行13-44]

| 方法 | 逻辑 | 行号 |
|------|------|------|
| `isMonthlyCard(VirtualCardVO)` | 判定虚拟卡是否月卡：`memberBusinessType=="15"(品牌饭卡bizType)` 且 `memberSubBusinessType=="2"(月卡信用卡)`。卡为 null 返回 false | 18-24 |
| `computeExpireDate(Date startTime, Integer expireDays)` | 计算过期时间点：从 startTime 起 +expireDays 天，取当天结束(23:59:59)。例：start=2024-07-01 23:00:00，expireDays=30 → 2024-07-31 23:59:59 | 34-38 |
| `shouldDefaultSelectMonthlyStep` | 月卡模拟勾选是否默认全量勾选档位：DUCC `defaultSelectMonthlyRechargePrice=true` 或 功能标 `defaultSelectMonthlyStepWhenCoverFee` 命中且可一单回本（详见 §3.7.4） | 32-79 [core:代码分析 2026-11] |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#5. MonthlyCardHelper 核心方法` |
