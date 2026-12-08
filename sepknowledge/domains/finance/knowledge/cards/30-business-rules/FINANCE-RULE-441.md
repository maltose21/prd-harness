---
schema_version: 1
id: FINANCE-RULE-441
type: business-rule
title: 7003 查不到积分商城商品
domain: finance
tags:
- '7003'
- 查不到积分商城商品查不到积分商城商品
- finance
- finance-EC-7003-L520
summary: 查不到积分商城商品｜用户提示：查不到积分商城商品
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-7003-L520
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 520
  legacy_end_line: 520
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
  conclusion: 查不到积分商城商品｜用户提示：查不到积分商城商品
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 7003 查不到积分商城商品

## 定义
查不到积分商城商品｜用户提示：查不到积分商城商品

## 结构
| 7003 | 查不到积分商城商品 | 查不到积分商城商品 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券` |
