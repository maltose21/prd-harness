---
schema_version: 1
id: SHOPPINGBEANS-RULE-020
type: business-rule
title: 商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记…
domain: shoppingbeans
tags:
- 商家后台支持批量追加多倍返活动业务ID
- 写入前需通过服务层校验并记录业务日志
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: 商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记录业务日志。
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
  legacy_id: admin.shoppingbeans.jd.local-R017
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: ShoppingBeansRebateServiceImpl.batchAddRebateActivityBusiness
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记录业务日志。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记…

## 定义
商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记录业务日志。

## 结构
- [admin.shoppingbeans.jd.local-R017] `ShoppingBeansRebateServiceImpl.batchAddRebateActivityBusiness`：商家后台支持批量追加多倍返活动业务ID，写入前需通过服务层校验并记录业务日志。(来源:TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceImpl.batchAddRebateActivityBusiness,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
