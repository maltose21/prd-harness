---
schema_version: 1
id: MALL-INT-029
type: integration
title: point-shop-sep · capabilities · T…
domain: mall
tags:
- capabilities
- TRD-批次1-point-shop-sep
- mall
- point-shop-sep:capabilities#TRD-批次1-point-shop-sep
summary: '[TRD-批次1-point-shop-sep] - TRD-2026-H1-1：提供外部积分兑换京豆/通兑平台能力，作为京豆商城新架构可选适配方向。 - TRD-2026-H2-3：提供汪贝、古井贡酒新架构所需的积分余额查询、扣减积分和扣减积分回滚。
  - TRD-2026-H2-15：提供手机号查用户与异业手机号模…'
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/capabilities.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep:capabilities#TRD-批次1-point-shop-sep
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/capabilities.md
  legacy_line: 34
  legacy_end_line: 42
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: point-shop-sep
  upstream: point-shop-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · capabilities · T…

## 定义
[TRD-批次1-point-shop-sep] - TRD-2026-H1-1：提供外部积分兑换京豆/通兑平台能力，作为京豆商城新架构可选适配方向。 - TRD-2026-H2-3：提供汪贝、古井贡酒新架构所需的积分余额查询、扣减积分和扣减积分回滚。 - TRD-2026-H2-15：提供手机号查用户与异业手机号模…

## 结构
#### [TRD-批次1-point-shop-sep]

- TRD-2026-H1-1：提供外部积分兑换京豆/通兑平台能力，作为京豆商城新架构可选适配方向。
- TRD-2026-H2-3：提供汪贝、古井贡酒新架构所需的积分余额查询、扣减积分和扣减积分回滚。
- TRD-2026-H2-15：提供手机号查用户与异业手机号模式相关的外部查询边界，需配套隐私授权。
- TRD-2025-Q3-7：提供新架构订单日志/兑换记录查询能力（代码已验证ScoreExchangeProviderServiceImpl.queryScoreExchangeList）。
- TRD-2025-Q4-积分商城异业迁移：提供外部积分供应商适配、积分渠道和积分池管理能力（代码已验证PointsBeanFactory、ScoreChannelServiceImpl）。
- TRD-2025-Q4-兑换虚拟组套：提供通兑兑换与回滚能力，但组套拆分规则需由上游商品/商城侧明确后再调用。
- TRD-2025-Q4-更新库存幂等：本仓只承接积分操作幂等/回滚方向，库存实物幂等仍应回到商城库存侧。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/capabilities.md#TRD-批次1-point-shop-sep` |
