---
schema_version: 1
id: SEP-INT-030
type: integration
title: jposMiddleware · capabilities · T…
domain: sep
tags:
- capabilities
- TRD-批次4-jposMiddleware
- sep
- jposMiddleware:capabilities#TRD-批次4-jposMiddleware
summary: '[TRD-批次4-jposMiddleware] - TRD-2025-Q2-32能力：对外门面需支持不查总条数的流水明细查询，降低PC分页场景count压力。 - TRD-2025-Q3-12能力：京豆流水隐藏需求要求门面侧具备按规则过滤/不展示特定流水的承接能力。
  - TRD-2025-Q3-余额汇总能力：Bea…'
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/capabilities.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jposMiddleware:capabilities#TRD-批次4-jposMiddleware
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/capabilities.md
  legacy_line: 25
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: jposMiddleware
  upstream: jposMiddleware
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · capabilities · T…

## 定义
[TRD-批次4-jposMiddleware] - TRD-2025-Q2-32能力：对外门面需支持不查总条数的流水明细查询，降低PC分页场景count压力。 - TRD-2025-Q3-12能力：京豆流水隐藏需求要求门面侧具备按规则过滤/不展示特定流水的承接能力。 - TRD-2025-Q3-余额汇总能力：Bea…

## 结构
#### [TRD-批次4-jposMiddleware]

- TRD-2025-Q2-32能力：对外门面需支持不查总条数的流水明细查询，降低PC分页场景count压力。
- TRD-2025-Q3-12能力：京豆流水隐藏需求要求门面侧具备按规则过滤/不展示特定流水的承接能力。
- TRD-2025-Q3-余额汇总能力：BeanQueryJsfFacade提供queryUserBeanSummary接口用于用户余额汇总信息查询。
- TRD-2025-其他-PC前后端分离能力：PC页面通过门面查询余额、明细、评论订单数和过期积分，前端不得直接拼底层服务。
- TRD-2026-H1-6能力：加油站登录态验签治理提供color网关pin获取和非color新JSF校验两条合规路径。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/capabilities.md#TRD-批次4-jposMiddleware` |
