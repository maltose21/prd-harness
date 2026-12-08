---
schema_version: 1
id: SHOPPINGBEANS-RULE-005
type: business-rule
title: Plus 返豆需写 ACF 台账
domain: shoppingbeans
tags:
- Plus 返豆需写 ACF 台账
- 购物返豆
- 返豆计算
- 实付金额
- 赠豆
- 改价返豆
- 调价扣减
- 实付扣减
summary: Plus 返豆需写 ACF 台账
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R004
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 10
  legacy_end_line: 10
  last_verified_basis: legacy_last_verified
  code_anchor: OrderGreenJpeasTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 业务规则要点
  conclusion: Plus 返豆需写 ACF 台账
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# Plus 返豆需写 ACF 台账

## 定义
Plus 返豆需写 ACF 台账

## 结构
- [admin.shoppingbeans.jd.local-R004] `OrderGreenJpeasTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：Plus 返豆需写 ACF 台账(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点` |
