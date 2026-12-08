---
schema_version: 1
id: POINTPAY-RULE-020
type: business-rule
title: 退款回滚积分
domain: point-pay
tags:
- 积分支付
- 积分商城监听退款消息后回滚该笔订单积分
- 新链路使用兑换单标识加
- BACK
- 构造回滚标识
- 与扣减标识可追踪对应
- point-pay
- point-pay-business-rules-020
summary: 积分商城监听退款消息后回滚该笔订单积分；新链路使用兑换单标识加 BACK 构造回滚标识，与扣减标识可追踪对应，Saga 回滚顺序不变
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#混合支付退款边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-020
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 81
  legacy_end_line: 81
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 混合支付退款边界
  conclusion: 积分商城监听退款消息后回滚该笔订单积分；新链路使用兑换单标识加 BACK 构造回滚标识，与扣减标识可追踪对应，Saga 回滚顺序不变
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款回滚积分

## 定义
积分商城监听退款消息后回滚该笔订单积分；新链路使用兑换单标识加 BACK 构造回滚标识，与扣减标识可追踪对应，Saga 回滚顺序不变

## 结构
| 退款回滚积分 | 积分商城监听退款消息后回滚该笔订单积分；新链路使用兑换单标识加 `_BACK` 构造回滚标识，与扣减标识可追踪对应，Saga 回滚顺序不变 | `[arch:fin-point-mall]` + `[arch:jingbean-core]` | [from:代码] fin-point-mall @ `657e912e9` `ScoreParamConverter.java:40-46,68-82` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#混合支付退款边界` |
