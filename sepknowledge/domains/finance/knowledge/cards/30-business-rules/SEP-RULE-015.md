---
schema_version: 1
id: SEP-RULE-015
type: business-rule
title: B-FIN-06 双空默认近三个月；只有一端时向另一端补三个月窗口…
domain: finance
tags:
- B-FIN-06
- fin-point-mall
- business-rule
- 代码同步
- finance
summary: 双空默认近三个月；只有一端时向另一端补三个月窗口，再执行 created range。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L344-L344
- applications/exchange/knowledge/responsibilities.md#L57-L57
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-FIN-06
  repo: fin-point-mall
  commit:
  - f402bc85a
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 双空默认近三个月；只有一端时向另一端补三个月窗口，再执行 created range。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-FIN-06
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/exchange/repository/converter/QueryBuilderConverter.java:84-107
gaps:
- 动作
---

# B-FIN-06 双空默认近三个月；只有一端时向另一端补三个月窗口…

## 定义
双空默认近三个月；只有一端时向另一端补三个月窗口，再执行 created range。

## 结构
双空默认近三个月；只有一端时向另一端补三个月窗口，再执行 created range。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L344-L344` |
