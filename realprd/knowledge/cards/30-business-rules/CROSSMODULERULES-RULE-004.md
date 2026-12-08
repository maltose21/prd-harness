---
schema_version: 1
id: CROSSMODULERULES-RULE-004
type: business-rule
title: cross-module-rules · 三、饭卡域 → 充值域
domain: cross-module-rules
tags:
- 三
- 饭卡域
- →
- 充值域
- cross-module-rules
- cross-module-rules:三、饭卡域 → 充值域
summary: 三、饭卡域 → 充值域 XM-5 月卡即买即用 → 代我充充值 超级月卡余额不足时触发代我充充值，涉及白条系统。 - 白条出账/还款不经过卡中台 - ⚠️ [需确认:研发] 充值域执行代我充时是否校验白条额度？ ---
confidence: tentative
source_refs:
- knowledge/domain/cross-module-rules.md#三、饭卡域 → 充值域
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: cross-module-rules:三、饭卡域 → 充值域
  legacy_type: section
  legacy_path: domain/cross-module-rules.md
  legacy_line: 55
  legacy_end_line: 63
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、饭卡域 → 充值域
  conclusion: 三、饭卡域 → 充值域 XM-5 月卡即买即用 → 代我充充值 超级月卡余额不足时触发代我充充值，涉及白条系统。 - 白条出账/还款不经过卡中台 - ⚠️ [需确认:研发] 充值域执行代我充时是否校验白条额度？ ---
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# cross-module-rules · 三、饭卡域 → 充值域

## 定义
三、饭卡域 → 充值域 XM-5 月卡即买即用 → 代我充充值 超级月卡余额不足时触发代我充充值，涉及白条系统。 - 白条出账/还款不经过卡中台 - ⚠️ [需确认:研发] 充值域执行代我充时是否校验白条额度？ ---

## 结构
#### 三、饭卡域 → 充值域

##### XM-5 月卡即买即用 → 代我充充值
超级月卡余额不足时触发代我充充值，涉及白条系统。
- 白条出账/还款不经过卡中台
- ⚠️ [需确认:研发] 充值域执行代我充时是否校验白条额度？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/cross-module-rules.md#三、饭卡域 → 充值域` |
