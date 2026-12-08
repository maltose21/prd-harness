---
schema_version: 1
id: WARESTOCK-RULE-031
type: business-rule
title: 商品查询保护（B-JD-07）
domain: ware-stock
tags:
- 商品库存
- 商品列表每页超过
- '50'
- 条返回新错误码
- '6110'
- 同页按业务类型
- ware-stock
- ware-stock-business-rules-031
summary: 商品列表每页超过 50 条返回新错误码 6110；同页按业务类型+类目缓存类目，保留优惠券扩展查询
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
  legacy_id: ware-stock-business-rules-031
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 商品列表每页超过 50 条返回新错误码 6110；同页按业务类型+类目缓存类目，保留优惠券扩展查询
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商品查询保护（B-JD-07）

## 定义
商品列表每页超过 50 条返回新错误码 6110；同页按业务类型+类目缓存类目，保留优惠券扩展查询

## 结构
| 商品查询保护（B-JD-07） | 商品列表每页超过 50 条返回新错误码 6110；同页按业务类型+类目缓存类目，保留优惠券扩展查询 | `[arch:jd-sep]` | [from:代码] jd-sep @ `49be2b9053` `WareCommonQueryListHandler.java:50-51,68-70`；`ShopResponseEnum.java:170` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
