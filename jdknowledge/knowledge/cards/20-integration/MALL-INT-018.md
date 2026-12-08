---
schema_version: 1
id: MALL-INT-018
type: integration
title: point-shop-sep-score · capabiliti…（3）
domain: mall
tags:
- capabilities
- C2. 积分风控和统计查询
- mall
- point-shop-sep-score:capabilities#C2. 积分风控和统计查询
summary: C2. 积分风控和统计查询 - 业务说明：校验渠道风控规则并查询用户、计划、商品维度积分变化统计。 - upstream： - 运营/商城/外部调用方 - downstream： - 风险规则 - ScoreChangeEsServiceImpl
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/capabilities.md#C2. 积分风控和统计查询
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:capabilities#C2. 积分风控和统计查询
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/capabilities.md
  legacy_line: 19
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep-score
  upstream: point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep-score · capabiliti…（3）

## 定义
C2. 积分风控和统计查询 - 业务说明：校验渠道风控规则并查询用户、计划、商品维度积分变化统计。 - upstream： - 运营/商城/外部调用方 - downstream： - 风险规则 - ScoreChangeEsServiceImpl

## 结构
##### C2. 积分风控和统计查询

- 业务说明：校验渠道风控规则并查询用户、计划、商品维度积分变化统计。
- upstream：
- 运营/商城/外部调用方
- downstream：
- 风险规则
- ScoreChangeEsServiceImpl

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/capabilities.md#C2. 积分风控和统计查询` |
