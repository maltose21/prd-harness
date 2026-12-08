---
schema_version: 1
id: SHOPPINGBEANS-RULE-033
type: business-rule
title: 订单补贴金信息AllowanceInfo/AllowanceDet…
domain: shoppingbeans
tags:
- 订单补贴金信息AllowanceInfo/AllowanceDetail结构
- 购物返豆
- 返豆计算
- 返豆
- 赠豆
- 改价返豆
- 调价扣减
- 实付扣减
summary: 订单补贴金信息结构（AllowanceInfo/AllowanceDetail），包含totalMoney/allowanceList/allowanceDetailList，其中allowanceDetail含type/money/skuUuidList/extInfo，用于实付金额扣减计算（如五星以旧换新补贴ty…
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
  legacy_id: admin.shoppingbeans.jd.local-R030
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_last_verified
  code_anchor: AllowanceInfo.java+OcsServiceImpl.getAllowance
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 订单补贴金信息结构（AllowanceInfo/AllowanceDetail），包含totalMoney/allowanceList/allowanceDetailList，其中allowanceDetail含type/money/skuUuidList/extInfo，用于实付金额扣减计算（如五星以旧换新补贴ty…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单补贴金信息AllowanceInfo/AllowanceDet…

## 定义
订单补贴金信息结构（AllowanceInfo/AllowanceDetail），包含totalMoney/allowanceList/allowanceDetailList，其中allowanceDetail含type/money/skuUuidList/extInfo，用于实付金额扣减计算（如五星以旧换新补贴ty…

## 结构
- [admin.shoppingbeans.jd.local-R030] `AllowanceInfo.java+OcsServiceImpl.getAllowance`：订单补贴金信息结构（AllowanceInfo/AllowanceDetail），包含totalMoney/allowanceList/allowanceDetailList，其中allowanceDetail含type/money/skuUuidList/extInfo，用于实付金额扣减计算（如五星以旧换新补贴type=19）。(来源:AllowanceInfo.java+OcsServiceImpl.java#L444-490,代码已验证getAllowance获取逻辑,last_verified:2026-09-10)

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
