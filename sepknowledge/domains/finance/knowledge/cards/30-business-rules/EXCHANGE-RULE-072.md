---
schema_version: 1
id: EXCHANGE-RULE-072
type: business-rule
title: 商铺兑换单查询时间边界（B-FIN-06）
domain: exchange
tags:
- 兑换
- exchange
- exchange-responsibilities-011
summary: 商铺兑换单查询时间边界（B-FIN-06） [arch:fin-point-mall] 创建时间两端都空时默认近三个月；只传一端时向另一端补三个月窗口后再查询 [from:代码] fin-point-mall @ f402bc85a
  QueryBuilderConverter.java:84-107
confidence: tentative
source_refs:
- applications/exchange/knowledge/responsibilities.md#2026-12-08 运维与查询职责增量
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-responsibilities-011
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/responsibilities.md
  legacy_line: 57
  legacy_end_line: 57
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 2026-12-08 运维与查询职责增量
  conclusion: 商铺兑换单查询时间边界（B-FIN-06） [arch:fin-point-mall] 创建时间两端都空时默认近三个月；只传一端时向另一端补三个月窗口后再查询 [from:代码] fin-point-mall @ f402bc85a
    QueryBuilderConverter.java:84-107
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商铺兑换单查询时间边界（B-FIN-06）

## 定义
商铺兑换单查询时间边界（B-FIN-06） [arch:fin-point-mall] 创建时间两端都空时默认近三个月；只传一端时向另一端补三个月窗口后再查询 [from:代码] fin-point-mall @ f402bc85a QueryBuilderConverter.java:84-107

## 结构
| 商铺兑换单查询时间边界（B-FIN-06） | `[arch:fin-point-mall]` | 创建时间两端都空时默认近三个月；只传一端时向另一端补三个月窗口后再查询 | [from:代码] fin-point-mall @ `f402bc85a` `QueryBuilderConverter.java:84-107` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/responsibilities.md#2026-12-08 运维与查询职责增量` |
