---
schema_version: 1
id: MALL-RULE-067
type: business-rule
title: 外部通兑接口可发起积分兑换
domain: mall
tags:
- 外部通兑接口可发起积分兑换
- 积分商城
- 库存
- 兑鸥
- 藏经阁
- 京豆商城
- 适配层
- mall
summary: 外部通兑接口可发起积分兑换
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep-R001
  legacy_type: rule
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: ExportApiController.exchangeScore
  source: code
  repo: point-shop-sep
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 外部通兑接口可发起积分兑换
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 外部通兑接口可发起积分兑换

## 定义
外部通兑接口可发起积分兑换

## 结构
- [point-shop-sep-R001] `ExportApiController.exchangeScore`：外部通兑接口可发起积分兑换(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/business-rules.md#业务规则要点` |
