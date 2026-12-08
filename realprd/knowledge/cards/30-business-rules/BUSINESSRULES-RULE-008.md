---
schema_version: 1
id: BUSINESSRULES-RULE-008
type: business-rule
title: business-rules · 结算域规则
domain: business-rules
tags:
- 结算域规则
- business-rules
- business-rules:结算域规则
summary: 结算域规则 规则 适用范围 来源 --- ------ --------- ------ T1 支持混合结算：一笔订单可同时使用E卡+品类卡+赠金 结算页 代码架构 T2 勾选时需做赠金试算和费用项抵扣分摊计算 结算页勾选 代码架构
  T3 使用和回滚都支持单卡和批量两种模式 结算使用/回滚 代码架构 ---
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#结算域规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:结算域规则
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 101
  legacy_end_line: 110
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 结算域规则
  conclusion: 结算域规则 规则 适用范围 来源 --- ------ --------- ------ T1 支持混合结算：一笔订单可同时使用E卡+品类卡+赠金 结算页 代码架构 T2 勾选时需做赠金试算和费用项抵扣分摊计算 结算页勾选
    代码架构 T3 使用和回滚都支持单卡和批量两种模式 结算使用/回滚 代码架构 ---
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 结算域规则

## 定义
结算域规则 规则 适用范围 来源 --- ------ --------- ------ T1 支持混合结算：一笔订单可同时使用E卡+品类卡+赠金 结算页 代码架构 T2 勾选时需做赠金试算和费用项抵扣分摊计算 结算页勾选 代码架构 T3 使用和回滚都支持单卡和批量两种模式 结算使用/回滚 代码架构 ---

## 结构
#### 结算域规则

| # | 规则 | 适用范围 | 来源 |
|---|------|---------|------|
| T1 | 支持混合结算：一笔订单可同时使用E卡+品类卡+赠金 | 结算页 | 代码架构 |
| T2 | 勾选时需做赠金试算和费用项抵扣分摊计算 | 结算页勾选 | 代码架构 |
| T3 | 使用和回滚都支持单卡和批量两种模式 | 结算使用/回滚 | 代码架构 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#结算域规则` |
