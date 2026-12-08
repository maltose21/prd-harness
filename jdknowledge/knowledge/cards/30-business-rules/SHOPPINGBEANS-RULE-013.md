---
schema_version: 1
id: SHOPPINGBEANS-RULE-013
type: business-rule
title: PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动…
domain: shoppingbeans
tags:
- PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合
- 受手动领取降级开关保护
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动领取降级开关保护。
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
  legacy_id: admin.shoppingbeans.jd.local-R010
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: ManualCollectServiceImpl.getManualCollectNumber
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动领取降级开关保护。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动…

## 定义
PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动领取降级开关保护。

## 结构
- [admin.shoppingbeans.jd.local-R010] `ManualCollectServiceImpl.getManualCollectNumber`：PIN维度待领取京豆总数由手动领取明细表按PIN和站点聚合，受手动领取降级开关保护。(来源:TRD-2025-Q2-23-PIN待领取豆系分,代码已验证ManualCollectServiceImpl.getManualCollectNumber,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
