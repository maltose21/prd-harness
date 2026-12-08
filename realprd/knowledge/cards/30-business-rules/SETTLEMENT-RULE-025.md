---
schema_version: 1
id: SETTLEMENT-RULE-025
type: business-rule
title: settlement · 历史坑与已排除方案
domain: settlement
tags:
- 历史坑与已排除方案
- settlement
- settlement:历史坑与已排除方案
summary: 历史坑与已排除方案 - 混合结算的分摊逻辑复杂：不同卡类型优先级规则不同（先赠后本 / 等比例 / 优先赠卡），需要注意费用项分摊 [来源:PM口述 2026-06-03] - 批量使用和批量回滚需保障幂等性 - 品牌卡和 E卡
  的查询逻辑不同（策略分发），前端看到的是统一列表 - 回滚 ≠ 退款：回滚仅用于提单过程…
confidence: tentative
source_refs:
- knowledge/product-facts/settlement.md#历史坑与已排除方案
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:历史坑与已排除方案
  legacy_type: section
  legacy_path: product-facts/settlement.md
  legacy_line: 45
  legacy_end_line: 51
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 历史坑与已排除方案
  conclusion: 历史坑与已排除方案 - 混合结算的分摊逻辑复杂：不同卡类型优先级规则不同（先赠后本 / 等比例 / 优先赠卡），需要注意费用项分摊 [来源:PM口述 2026-06-03] - 批量使用和批量回滚需保障幂等性 - 品牌卡和
    E卡 的查询逻辑不同（策略分发），前端看到的是统一列表 - 回滚 ≠ 退款：回滚仅用于提单过程…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 历史坑与已排除方案

## 定义
历史坑与已排除方案 - 混合结算的分摊逻辑复杂：不同卡类型优先级规则不同（先赠后本 / 等比例 / 优先赠卡），需要注意费用项分摊 [来源:PM口述 2026-06-03] - 批量使用和批量回滚需保障幂等性 - 品牌卡和 E卡 的查询逻辑不同（策略分发），前端看到的是统一列表 - 回滚 ≠ 退款：回滚仅用于提单过程…

## 结构
#### 历史坑与已排除方案

- 混合结算的分摊逻辑复杂：不同卡类型优先级规则不同（先赠后本 / 等比例 / 优先赠卡），需要注意费用项分摊 [来源:PM口述 2026-06-03]
- 批量使用和批量回滚需保障幂等性
- 品牌卡和 E卡 的查询逻辑不同（策略分发），前端看到的是统一列表
- 回滚 ≠ 退款：回滚仅用于提单过程中同步失败场景；订单取消走退款系统（聚宝盆），不经过卡中台 [来源:PM口述 2026-06-03]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/settlement.md#历史坑与已排除方案` |
