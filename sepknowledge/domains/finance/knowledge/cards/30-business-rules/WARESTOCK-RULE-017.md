---
schema_version: 1
id: WARESTOCK-RULE-017
type: business-rule
title: 库存三层不变式（已放开）
domain: ware-stock
tags:
- 商品库存
- 代码中曾定义
- 活动商品库存
- 商品预占库存
- 活动商品已兑换数量
- 的一致性校验
- ware-stock
- ware-stock-business-rules-017
summary: 代码中曾定义「活动商品库存 = 商品预占库存 + 活动商品已兑换数量」的一致性校验，归还场景下此校验已被注释关闭
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-017
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 代码中曾定义「活动商品库存 = 商品预占库存 + 活动商品已兑换数量」的一致性校验，归还场景下此校验已被注释关闭
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存三层不变式（已放开）

## 定义
代码中曾定义「活动商品库存 = 商品预占库存 + 活动商品已兑换数量」的一致性校验，归还场景下此校验已被注释关闭

## 结构
| 库存三层不变式（已放开） | 代码中曾定义「活动商品库存 = 商品预占库存 + 活动商品已兑换数量」的一致性校验，归还场景下此校验已被注释关闭 | `[arch:jd-sep]` | [from:代码注释] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
