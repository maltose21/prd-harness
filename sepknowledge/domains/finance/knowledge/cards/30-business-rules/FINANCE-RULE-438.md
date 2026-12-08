---
schema_version: 1
id: FINANCE-RULE-438
type: business-rule
title: error-codes · 7xxx 接口权限 / 防重 / 结算…
domain: finance
tags:
- error-codes
- 7xxx 接口权限 / 防重 / 结算页
- finance
- finance:error-codes.md#7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
summary: 7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 513
  legacy_end_line: 526
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
  conclusion: 7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 7xxx 接口权限 / 防重 / 结算…

## 定义
7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券

## 结构
##### 7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 7000 | 无权访问接口服务 | 无权访问接口服务 |
| **7001** | **此时排队兑换的人太多，休息一会儿再试试吧~~~** | **此时排队兑换的人太多，休息一会儿再试试吧~~~** |
| 7002 | 目前新版结算页仅支持京东用户 | 目前新版结算页仅支持京东用户 |
| 7003 | 查不到积分商城商品 | 查不到积分商城商品 |
| 7014 | 很抱歉，商品已兑完，请您看一下其他活动吧~（ERP金额变化） | 同左 |
| 7015 | 您当前未在京东完成车辆绑定，请您绑定车辆后再进行兑换～ | 同左 |
| 7016 | 很遗憾，本次兑换失败。去看看其他可兑换的服务吧，总有一款适合你！ | 同左 |

> 注：`ERROR_NOT_REPEAT_REQUEST(7001)` 在 `ScoreServiceImpl` 两处抛出，属积分服务防重/限流保护。文案于 2026-06 由「请求太快了」改为「此时排队兑换的人太多，休息一会儿再试试吧~~~」。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#7xxx 接口权限 / 防重 / 结算页 / 车辆 / 优惠券` |
