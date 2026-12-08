---
schema_version: 1
id: SHOPPINGBEANS-RULE-032
type: business-rule
title: POP商家调价优惠资产项236，负向扣减项
domain: shoppingbeans
tags:
- POP商家调价优惠资产项236
- 负向扣减项
- 购物返豆
- 返豆计算
- 返豆
- 赠豆
- 改价返豆
- 调价扣减
summary: POP商家调价优惠资产项236，负向扣减项，影响实付金额计算；扣减逻辑由checkSubTractOcsType配置化控制。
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
  legacy_id: admin.shoppingbeans.jd.local-R029
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_last_verified
  code_anchor: OcsServiceImpl.PRICE_ADJUST+checkSubTractOcsType
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: POP商家调价优惠资产项236，负向扣减项，影响实付金额计算；扣减逻辑由checkSubTractOcsType配置化控制。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# POP商家调价优惠资产项236，负向扣减项

## 定义
POP商家调价优惠资产项236，负向扣减项，影响实付金额计算；扣减逻辑由checkSubTractOcsType配置化控制。

## 结构
- [admin.shoppingbeans.jd.local-R029] `OcsServiceImpl.PRICE_ADJUST+checkSubTractOcsType`：POP商家调价优惠资产项236，负向扣减项，影响实付金额计算；扣减逻辑由checkSubTractOcsType配置化控制。(来源:OcsServiceImpl.java#L102+L338-398,代码已验证PRICE_ADJUST=236+checkSubTractOcsType配置方法,last_verified:2026-09-10)

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
