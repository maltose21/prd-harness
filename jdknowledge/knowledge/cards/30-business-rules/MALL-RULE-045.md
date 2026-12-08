---
schema_version: 1
id: MALL-RULE-045
type: business-rule
title: fin-point-mall · common-risks · T…
domain: mall
tags:
- common-risks
- TRD-批次1-fin-point-mall
- mall
- fin-point-mall:common-risks#TRD-批次1-fin-point-mall
summary: '[TRD-批次1-fin-point-mall] - TRD-2026-H1-1：成本分摊金额与优惠金额不一致会导致提报或结算资损，PRD需写清金额校验口径。 - TRD-2026-H1-1：开启每日兑换时间段后，活动总周期与当天时间段双重校验不一致会造成可兑/不可兑误判。
  - TRD-2026-H1-5： roll…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/common-risks.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:common-risks#TRD-批次1-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/common-risks.md
  legacy_line: 16
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: section
  trigger: TRD-批次1-fin-point-mall
  conclusion: '[TRD-批次1-fin-point-mall] - TRD-2026-H1-1：成本分摊金额与优惠金额不一致会导致提报或结算资损，PRD需写清金额校验口径。 - TRD-2026-H1-1：开启每日兑换时间段后，活动总周期与当天时间段双重校验不一致会造成可兑/不可兑误判。
    - TRD-2026-H1-5： roll…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · common-risks · T…

## 定义
[TRD-批次1-fin-point-mall] - TRD-2026-H1-1：成本分摊金额与优惠金额不一致会导致提报或结算资损，PRD需写清金额校验口径。 - TRD-2026-H1-1：开启每日兑换时间段后，活动总周期与当天时间段双重校验不一致会造成可兑/不可兑误判。 - TRD-2026-H1-5： roll…

## 结构
#### [TRD-批次1-fin-point-mall]

- TRD-2026-H1-1：成本分摊金额与优惠金额不一致会导致提报或结算资损，PRD需写清金额校验口径。
- TRD-2026-H1-1：开启每日兑换时间段后，活动总周期与当天时间段双重校验不一致会造成可兑/不可兑误判。
- TRD-2026-H1-5：`rollbackType`传错会把仅退积分误走作废权益，需写明默认值、白名单和错误返回。
- TRD-2026-H2-7：地址加密治理不允许密文和明文长期并存，历史刷数和比对任务失败会留下高敏字段风险。
- TRD-2026-H2-15：手机号-手机号模式切换前必须让plus下架活动商品，否则存量pin-手机号模式与新模式并发会卡单。
- TRD-2025-Q4-更新库存幂等：库存更新/回滚缺少幂等键会导致重复扣减或重复返还（代码已验证ActivityWareSliceUtil.buildStockSliceIdempotentKey）。
- TRD-2025-Q3-17：ERP库存接口超时或无货拦截不符合预期会直接影响兑换成功率，需监控库存拦截报错（代码已验证AreaStockGatewayImpl.queryAreaStockStateGlobal）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/common-risks.md#TRD-批次1-fin-point-mall` |
