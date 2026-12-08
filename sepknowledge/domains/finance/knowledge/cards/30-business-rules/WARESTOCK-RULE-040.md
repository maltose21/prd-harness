---
schema_version: 1
id: WARESTOCK-RULE-040
type: business-rule
title: 当前活动或活动商品状态不支持归还库存
domain: ware-stock
tags:
- 商品库存
- '6051'
- ware-stock
- ware-stock-business-rules-040
summary: '6051'
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#归还盈余库存（商家后台手动触发）`[arch:jd-sep]`
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-040
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 116
  legacy_end_line: 116
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 归还盈余库存（商家后台手动触发）`[arch:jd-sep]`
  conclusion: '6051'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 当前活动或活动商品状态不支持归还库存

## 定义
6051

## 结构
| 当前活动或活动商品状态不支持归还库存 | 6051 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#归还盈余库存（商家后台手动触发）`[arch:jd-sep]`` |
