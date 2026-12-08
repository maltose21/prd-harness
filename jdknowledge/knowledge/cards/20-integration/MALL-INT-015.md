---
schema_version: 1
id: MALL-INT-015
type: integration
title: fin-point-mall · responsibilities…（4）
domain: mall
tags:
- responsibilities
- TRD-批次1-fin-point-mall
- mall
- fin-point-mall:responsibilities#TRD-批次1-fin-point-mall
summary: '[TRD-批次1-fin-point-mall] - 负责新积分商城C端兑换链路：活动商品校验、提交兑换、sendPay透传和订单域参数组装（来源:TRD-2026-H1-1-京豆商城设计）。 - 负责新积分商城取消兑换链路：接收
  rollbackType 、记录原始入参、按白名单拦截仅退积分权益作废逻辑（来源:TR…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/responsibilities.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:responsibilities#TRD-批次1-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/responsibilities.md
  legacy_line: 22
  legacy_end_line: 29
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

# fin-point-mall · responsibilities…（4）

## 定义
[TRD-批次1-fin-point-mall] - 负责新积分商城C端兑换链路：活动商品校验、提交兑换、sendPay透传和订单域参数组装（来源:TRD-2026-H1-1-京豆商城设计）。 - 负责新积分商城取消兑换链路：接收 rollbackType 、记录原始入参、按白名单拦截仅退积分权益作废逻辑（来源:TR…

## 结构
#### [TRD-批次1-fin-point-mall]

- 负责新积分商城C端兑换链路：活动商品校验、提交兑换、sendPay透传和订单域参数组装（来源:TRD-2026-H1-1-京豆商城设计）。
- 负责新积分商城取消兑换链路：接收`rollbackType`、记录原始入参、按白名单拦截仅退积分权益作废逻辑（来源:TRD-2026-H1-5-取消兑换回滚标识）。
- 负责新架构隐私字段治理：物流地址密文字段、手机号密文字段、历史数据刷数和明密文比对任务（来源:TRD-2026-H2-7-地址加密;TRD-2026-H2-15-异业手机号模式）。
- 负责京豆通/plus相关消费侧兑换适配，不负责plus侧权益资格本身的最终管理（来源:TRD-2026-H1-20-京豆通uat风控;TRD-2025-Q4-1_8plus需求）。
- 负责新老架构迁移白名单和转发规则在本仓兑换链路中的执行，不把老sepsoa后台活动管理职责写成本仓职责（来源:TRD-2026-H2-3-汪贝古井贡酒迁移）。
- 与jd-sep协同时，本仓主要承接新兑换订单和新架构兑换执行，jd-sep继续承接老商城活动/商品配置与sepsoa异步任务（来源:TRD-2026-H1-5-取消兑换回滚标识）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/responsibilities.md#TRD-批次1-fin-point-mall` |
