---
schema_version: 1
id: SHOPPINGBEANS-RULE-018
type: business-rule
title: 京豆多倍返预返受 rebatePredictSwitch 控制
domain: shoppingbeans
tags:
- 京豆多倍返预返受 rebatePredictSwitch 控制
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
- 调价扣减
summary: 京豆多倍返预返受 rebatePredictSwitch 控制；命中大盘商品标黑名单不计算，多倍返按当前时间查询有效活动规则并乘以购买数量。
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
  legacy_id: admin.shoppingbeans.jd.local-R015
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: RebatePredictPointsHandler.calcPoints
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 京豆多倍返预返受 rebatePredictSwitch 控制；命中大盘商品标黑名单不计算，多倍返按当前时间查询有效活动规则并乘以购买数量。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 京豆多倍返预返受 rebatePredictSwitch 控制

## 定义
京豆多倍返预返受 rebatePredictSwitch 控制；命中大盘商品标黑名单不计算，多倍返按当前时间查询有效活动规则并乘以购买数量。

## 结构
- [admin.shoppingbeans.jd.local-R015] `RebatePredictPointsHandler.calcPoints`：京豆多倍返预返受 `rebatePredictSwitch` 控制；命中大盘商品标黑名单不计算，多倍返按当前时间查询有效活动规则并乘以购买数量。(来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q2-16-配置文件,代码已验证RebatePredictPointsHandler.calcPoints,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
