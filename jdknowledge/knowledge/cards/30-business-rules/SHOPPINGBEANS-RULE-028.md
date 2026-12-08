---
schema_version: 1
id: SHOPPINGBEANS-RULE-028
type: business-rule
title: 青绿发分work按giveType区分发放场景，美妆无礼盒场景使用…
domain: shoppingbeans
tags:
- 青绿发分work按giveType区分发放场景
- 美妆无礼盒场景使用订单子单信息和专用memo落账
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: 青绿发分work按giveType区分发放场景，美妆无礼盒场景使用订单子单信息和专用memo落账。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R025
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  code_anchor: OrderGreenJpeasTaskWorkServiceImpl.greenAwardJpeas
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 青绿发分work按giveType区分发放场景，美妆无礼盒场景使用订单子单信息和专用memo落账。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 青绿发分work按giveType区分发放场景，美妆无礼盒场景使用…

## 定义
青绿发分work按giveType区分发放场景，美妆无礼盒场景使用订单子单信息和专用memo落账。

## 结构
- [admin.shoppingbeans.jd.local-R025] `OrderGreenJpeasTaskWorkServiceImpl.greenAwardJpeas`：青绿发分work按giveType区分发放场景，美妆无礼盒场景使用订单子单信息和专用memo落账。(来源:TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenJpeasTaskWorkServiceImpl.greenAwardJpeas,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
