---
schema_version: 1
id: SHOPPINGBEANS-RULE-017
type: business-rule
title: 购物车/商详预返接口在降级时返回0豆和空明细
domain: shoppingbeans
tags:
- 购物车/商详预返接口在降级时返回0豆和空明细
- 购物返豆
- 返豆计算
- 实付金额
- 赠豆
- 改价返豆
- 调价扣减
- 实付扣减
summary: 购物车/商详预返接口在降级时返回0豆和空明细；正常链路先算大盘返豆，再并行计算PLUS、品牌、多倍返扩展点，并异步补充SKU商业化积分信息。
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
  legacy_id: admin.shoppingbeans.jd.local-R014
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 28
  legacy_end_line: 28
  last_verified_basis: legacy_last_verified
  code_anchor: ShoppingBeansRpcServiceImpl.queryPredictPoints
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 购物车/商详预返接口在降级时返回0豆和空明细；正常链路先算大盘返豆，再并行计算PLUS、品牌、多倍返扩展点，并异步补充SKU商业化积分信息。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 购物车/商详预返接口在降级时返回0豆和空明细

## 定义
购物车/商详预返接口在降级时返回0豆和空明细；正常链路先算大盘返豆，再并行计算PLUS、品牌、多倍返扩展点，并异步补充SKU商业化积分信息。

## 结构
- [admin.shoppingbeans.jd.local-R014] `ShoppingBeansRpcServiceImpl.queryPredictPoints`：购物车/商详预返接口在降级时返回0豆和空明细；正常链路先算大盘返豆，再并行计算PLUS、品牌、多倍返扩展点，并异步补充SKU商业化积分信息。(来源:TRD-2025-Q2-29-商详屏蔽返豆信息+TRD-2026-H2-9-购物车预返豆批量查询接口,代码已验证ShoppingBeansRpcServiceImpl.queryPredictPoints,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
