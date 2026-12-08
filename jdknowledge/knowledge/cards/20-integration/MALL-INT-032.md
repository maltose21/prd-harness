---
schema_version: 1
id: MALL-INT-032
type: integration
title: point-shop-sep · events · TRD-批次1…
domain: mall
tags:
- events
- TRD-批次1-point-shop-sep
- mall
- point-shop-sep:events#TRD-批次1-point-shop-sep
summary: '[TRD-批次1-point-shop-sep] - TRD-2025-Q3-7： ScoreExchangeProviderServiceImpl.exchangeOperateAsync 触发异步通兑处理，查询侧需支持处理中结果。
  - TRD-2025-Q3-7： ScoreExchangeProviderSer…'
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/events.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep:events#TRD-批次1-point-shop-sep
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/events.md
  legacy_line: 12
  legacy_end_line: 19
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

# point-shop-sep · events · TRD-批次1…

## 定义
[TRD-批次1-point-shop-sep] - TRD-2025-Q3-7： ScoreExchangeProviderServiceImpl.exchangeOperateAsync 触发异步通兑处理，查询侧需支持处理中结果。 - TRD-2025-Q3-7： ScoreExchangeProviderSer…

## 结构
#### [TRD-批次1-point-shop-sep]

- TRD-2025-Q3-7：`ScoreExchangeProviderServiceImpl.exchangeOperateAsync`触发异步通兑处理，查询侧需支持处理中结果。
- TRD-2025-Q3-7：`ScoreExchangeProviderServiceImpl.queryScoreExchangeList`用于订单日志/兑换记录分页查询。
- TRD-2025-Q4-积分商城异业迁移：外部积分供应商适配失败会抛BusinessException，需要调用方记录失败原因。
- TRD-2026-H2-3：汪贝/古井贡酒新架构迁移需要在切流前配置店铺库存模式、兑换转发规则、白名单和黑名单。
- TRD-2026-H1-1：京豆通结算写XML把`jingbeanCostDetail`和`promoCostDetail`按节点写入结算结构。
- TRD-2026-H2-15：手机号模式查询/透传事件需避免在日志、消息和回调中输出明文手机号。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/events.md#TRD-批次1-point-shop-sep` |
