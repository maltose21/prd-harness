---
schema_version: 1
id: CROSSMODULERULES-RULE-003
type: business-rule
title: cross-module-rules · 二、推荐域 ↔ 结算域
domain: cross-module-rules
tags:
- 二
- 推荐域
- ↔
- 结算域
- cross-module-rules
- cross-module-rules:二、推荐域 ↔ 结算域
summary: 二、推荐域 ↔ 结算域 XM-2 可用卡状态一致性 推荐域和结算域各自独立查礼品卡系统，两次查询间余额可能变化。 - 设计决策：结算域的查卡结果为准，推荐域结果仅作参考 - 推荐域第一步全量返回，结算域第二步做完整校验 XM-4
  抵扣分摊规则对推荐金额的影响 结算域对不同卡类型有不同的本赠金抵扣优先级（超市卡先赠后本…
confidence: tentative
source_refs:
- knowledge/domain/cross-module-rules.md#二、推荐域 ↔ 结算域
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: cross-module-rules:二、推荐域 ↔ 结算域
  legacy_type: section
  legacy_path: domain/cross-module-rules.md
  legacy_line: 42
  legacy_end_line: 54
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、推荐域 ↔ 结算域
  conclusion: 二、推荐域 ↔ 结算域 XM-2 可用卡状态一致性 推荐域和结算域各自独立查礼品卡系统，两次查询间余额可能变化。 - 设计决策：结算域的查卡结果为准，推荐域结果仅作参考 - 推荐域第一步全量返回，结算域第二步做完整校验
    XM-4 抵扣分摊规则对推荐金额的影响 结算域对不同卡类型有不同的本赠金抵扣优先级（超市卡先赠后本…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# cross-module-rules · 二、推荐域 ↔ 结算域

## 定义
二、推荐域 ↔ 结算域 XM-2 可用卡状态一致性 推荐域和结算域各自独立查礼品卡系统，两次查询间余额可能变化。 - 设计决策：结算域的查卡结果为准，推荐域结果仅作参考 - 推荐域第一步全量返回，结算域第二步做完整校验 XM-4 抵扣分摊规则对推荐金额的影响 结算域对不同卡类型有不同的本赠金抵扣优先级（超市卡先赠后本…

## 结构
#### 二、推荐域 ↔ 结算域

##### XM-2 可用卡状态一致性
推荐域和结算域各自独立查礼品卡系统，两次查询间余额可能变化。
- 设计决策：结算域的查卡结果为准，推荐域结果仅作参考
- 推荐域第一步全量返回，结算域第二步做完整校验

##### XM-4 抵扣分摊规则对推荐金额的影响
结算域对不同卡类型有不同的本赠金抵扣优先级（超市卡先赠后本/品牌卡等比例/E卡优先赠卡）。
- ⚠️ [需确认:产品] 推荐域收到的 payAmount 是否已经过结算域分摊计算？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/cross-module-rules.md#二、推荐域 ↔ 结算域` |
