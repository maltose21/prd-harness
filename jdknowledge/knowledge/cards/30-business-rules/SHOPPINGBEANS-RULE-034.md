---
schema_version: 1
id: SHOPPINGBEANS-RULE-034
type: business-rule
title: 购物返豆实返扣减236调价资产
domain: shoppingbeans
tags:
- 购物返豆实返扣减236调价资产
- 返豆计算
- 实付金额
- 赠豆
- 改价返豆
- 调价扣减
- 实付扣减
- 236调价优惠
summary: 购物返豆实返扣减236调价资产：计算购物返豆实返时，需将236-调价优惠（负向资产）扣减；资产拆分到商品行；PLUS侧使用大盘基础值，会有数值影响但不涉及改造。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-10'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R031
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 45
  legacy_end_line: 45
  last_verified_basis: legacy_last_verified
  code_anchor: PRD-20需求1
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 购物返豆实返扣减236调价资产：计算购物返豆实返时，需将236-调价优惠（负向资产）扣减；资产拆分到商品行；PLUS侧使用大盘基础值，会有数值影响但不涉及改造。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 购物返豆实返扣减236调价资产

## 定义
购物返豆实返扣减236调价资产：计算购物返豆实返时，需将236-调价优惠（负向资产）扣减；资产拆分到商品行；PLUS侧使用大盘基础值，会有数值影响但不涉及改造。

## 结构
- [admin.shoppingbeans.jd.local-R031] 购物返豆实返扣减236调价资产：计算购物返豆实返时，需将236-调价优惠（负向资产）扣减；资产拆分到商品行；PLUS侧使用大盘基础值，会有数值影响但不涉及改造。(来源:PRD-20 V1.1需求1+业务@刘钰确认,业务规则未代码确认,last_verified:2026-09-10)

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
