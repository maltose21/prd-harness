---
schema_version: 1
id: SEP-INT-011
type: integration
title: jd-sep · capabilities · C2. 兑换限制与…
domain: sep
tags:
- capabilities
- C2. 兑换限制与取消规则分流
- sep
- jd-sep:capabilities#C2. 兑换限制与取消规则分流
summary: C2. 兑换限制与取消规则分流 - 业务说明：按新老开关、业务组和订单状态决定兑换限制与取消处理。 - upstream： - 兑换提交/取消调用方 - downstream： - fin-point-mall 新订单域 -
  老 jd-sep 订单与库存处理
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/capabilities.md#C2. 兑换限制与取消规则分流
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:capabilities#C2. 兑换限制与取消规则分流
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/capabilities.md
  legacy_line: 18
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · capabilities · C2. 兑换限制与…

## 定义
C2. 兑换限制与取消规则分流 - 业务说明：按新老开关、业务组和订单状态决定兑换限制与取消处理。 - upstream： - 兑换提交/取消调用方 - downstream： - fin-point-mall 新订单域 - 老 jd-sep 订单与库存处理

## 结构
##### C2. 兑换限制与取消规则分流

- 业务说明：按新老开关、业务组和订单状态决定兑换限制与取消处理。
- upstream：
- 兑换提交/取消调用方
- downstream：
- fin-point-mall 新订单域
- 老 jd-sep 订单与库存处理

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/capabilities.md#C2. 兑换限制与取消规则分流` |
