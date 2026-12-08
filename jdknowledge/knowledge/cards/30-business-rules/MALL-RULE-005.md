---
schema_version: 1
id: MALL-RULE-005
type: business-rule
title: 支持同步旧活动到新订单限制域
domain: mall
tags:
- 支持同步旧活动到新订单限制域
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 支持同步旧活动到新订单限制域
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R004
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 10
  legacy_end_line: 10
  last_verified_basis: legacy_last_verified
  code_anchor: SyncExchangeOrderLimitController.syncActivity
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 支持同步旧活动到新订单限制域
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 支持同步旧活动到新订单限制域

## 定义
支持同步旧活动到新订单限制域

## 结构
- [fin-point-mall-R004] `SyncExchangeOrderLimitController.syncActivity`：支持同步旧活动到新订单限制域(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#业务规则要点` |
