---
schema_version: 1
id: MALL-INT-002
type: integration
title: fin-point-mall · capabilities · C…
domain: mall
tags:
- capabilities
- C1. 新兑换订单取消与日志查询
- mall
- fin-point-mall:capabilities#C1. 新兑换订单取消与日志查询
summary: C1. 新兑换订单取消与日志查询 - 业务说明：对新链路兑换订单进行可取消校验、混合支付取消判断和订单日志查询。 - upstream： - jd-sep 分流入口 - 用户端/商家端取消调用 - downstream： -
  point-shop-sep-score 积分操作 - 支付/库存/优惠券/日志存储
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/capabilities.md#C1. 新兑换订单取消与日志查询
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:capabilities#C1. 新兑换订单取消与日志查询
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  upstream: fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · capabilities · C…

## 定义
C1. 新兑换订单取消与日志查询 - 业务说明：对新链路兑换订单进行可取消校验、混合支付取消判断和订单日志查询。 - upstream： - jd-sep 分流入口 - 用户端/商家端取消调用 - downstream： - point-shop-sep-score 积分操作 - 支付/库存/优惠券/日志存储

## 结构
##### C1. 新兑换订单取消与日志查询

- 业务说明：对新链路兑换订单进行可取消校验、混合支付取消判断和订单日志查询。
- upstream：
- jd-sep 分流入口
- 用户端/商家端取消调用
- downstream：
- point-shop-sep-score 积分操作
- 支付/库存/优惠券/日志存储

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/capabilities.md#C1. 新兑换订单取消与日志查询` |
