---
schema_version: 1
id: EXCHANGE-RULE-070
type: business-rule
title: 异常 Saga 积压查询与单事务手动恢复入口（B-JD-01）
domain: exchange
tags:
- 兑换
- exchange
- exchange-responsibilities-009
summary: →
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
  legacy_id: exchange-responsibilities-009
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/responsibilities.md
  legacy_line: 55
  legacy_end_line: 55
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 2026-12-08 运维与查询职责增量
  conclusion: →
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 异常 Saga 积压查询与单事务手动恢复入口（B-JD-01）

## 定义
→

## 结构
| 异常 Saga 积压查询与单事务手动恢复入口（B-JD-01） | `[arch:jd-sep]` → `[arch:fin-point-mall]` | 运营后台新增查询和恢复入口并转发新架构；查询默认 10 条、上限 50 条，恢复业务结果与实际是否恢复分开返回 | [from:代码] jd-sep @ `2313604472` `ExchangeOrderRecoveryController.java:44-150` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/responsibilities.md#2026-12-08 运维与查询职责增量` |
