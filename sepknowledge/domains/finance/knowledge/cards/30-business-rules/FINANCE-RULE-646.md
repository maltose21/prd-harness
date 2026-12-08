---
schema_version: 1
id: FINANCE-RULE-646
type: business-rule
title: P8 配置三层下放（man→shop→C）
domain: finance
tags:
- P8
- 配置三层下放
- man
- shop
- C
- 配置在运营后台
- finance
- finance-factor-P8
summary: 配置在运营后台(man)设置 → 商家端(shop)漏出哪些选项 → C端按配置走哪个分支？三层各自的值域/默认值/是否必选？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#配置类因子（补充：积分商城三层下放）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-P8
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 235
  legacy_end_line: 235
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 配置类因子（补充：积分商城三层下放）
  conclusion: 配置在运营后台(man)设置 → 商家端(shop)漏出哪些选项 → C端按配置走哪个分支？三层各自的值域/默认值/是否必选？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P8 配置三层下放（man→shop→C）

## 定义
配置在运营后台(man)设置 → 商家端(shop)漏出哪些选项 → C端按配置走哪个分支？三层各自的值域/默认值/是否必选？

## 结构
| P8 | 配置三层下放（man→shop→C）| 配置在运营后台(man)设置 → 商家端(shop)漏出哪些选项 → C端按配置走哪个分支？三层各自的值域/默认值/是否必选？ | 配置层级断裂、C端取不到配置 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#配置类因子（补充：积分商城三层下放）` |
