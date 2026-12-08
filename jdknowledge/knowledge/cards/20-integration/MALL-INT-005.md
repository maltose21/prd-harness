---
schema_version: 1
id: MALL-INT-005
type: integration
title: fin-point-mall · capabilities · T…
domain: mall
tags:
- capabilities
- TRD-批次1-fin-point-mall
- mall
- fin-point-mall:capabilities#TRD-批次1-fin-point-mall
summary: '[TRD-批次1-fin-point-mall] - TRD-2026-H1-1：承接京豆商城新架构兑换提单能力，读取活动商品缓存中的促销/京豆成本分摊记录并向通下透传。 - TRD-2026-H1-5：承接取消兑换JSF能力，支持默认回收权益+退积分和仅退积分两种回滚类型。
  - TRD-2026-H1-20：承接京…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/capabilities.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:capabilities#TRD-批次1-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/capabilities.md
  legacy_line: 33
  legacy_end_line: 42
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: fin-point-mall
  upstream: fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · capabilities · T…

## 定义
[TRD-批次1-fin-point-mall] - TRD-2026-H1-1：承接京豆商城新架构兑换提单能力，读取活动商品缓存中的促销/京豆成本分摊记录并向通下透传。 - TRD-2026-H1-5：承接取消兑换JSF能力，支持默认回收权益+退积分和仅退积分两种回滚类型。 - TRD-2026-H1-20：承接京…

## 结构
#### [TRD-批次1-fin-point-mall]

- TRD-2026-H1-1：承接京豆商城新架构兑换提单能力，读取活动商品缓存中的促销/京豆成本分摊记录并向通下透传。
- TRD-2026-H1-5：承接取消兑换JSF能力，支持默认回收权益+退积分和仅退积分两种回滚类型。
- TRD-2026-H1-20：承接京豆通兑换风控能力，对ERP、支付券、异业兑换接营销风控拦截。
- TRD-2026-H2-7：承接新积分商城兑换单物流地址高敏字段加密、历史刷数和明密文比对能力。
- TRD-2026-H2-15：承接plus异业手机号-手机号模式兑换，校验手机号、存储加密手机号并向权益发放透传。
- TRD-2026-H2-3：承接汪贝/古井贡酒店铺迁移新架构后的余额查询、积分扣减和扣减回滚接口适配。
- TRD-2025-Q3-17：承接ERP订单库存验资能力，通过区域库存状态接口在兑换前判断是否可兑（代码已验证AreaStockGatewayImpl.queryAreaStockStateGlobal）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/capabilities.md#TRD-批次1-fin-point-mall` |
