---
schema_version: 1
id: SHOPPINGBEANS-INT-002
type: integration
title: admin.shoppingbeans.jd.local · ca…（2）
domain: shoppingbeans
tags:
- capabilities
- C1. 购物返豆计算与台账
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C1. 购物返豆计算与台账
summary: C1. 购物返豆计算与台账 - 业务说明：按订单和业务线计算返豆，写入订单台账/ACF 台账，并支持退款台账。 - upstream： - 购物返豆订单/退款任务 - 后台查询 - downstream： - ACF 台账库
  - 京豆/积分发放服务 - 订单消息
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C1. 购物返豆计算与台账
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C1. 购物返豆计算与台账
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 7
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · ca…（2）

## 定义
C1. 购物返豆计算与台账 - 业务说明：按订单和业务线计算返豆，写入订单台账/ACF 台账，并支持退款台账。 - upstream： - 购物返豆订单/退款任务 - 后台查询 - downstream： - ACF 台账库 - 京豆/积分发放服务 - 订单消息

## 结构
##### C1. 购物返豆计算与台账

- 业务说明：按订单和业务线计算返豆，写入订单台账/ACF 台账，并支持退款台账。
- upstream：
- 购物返豆订单/退款任务
- 后台查询
- downstream：
- ACF 台账库
- 京豆/积分发放服务
- 订单消息

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C1. 购物返豆计算与台账` |
