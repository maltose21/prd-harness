---
schema_version: 1
id: SEP-INT-015
type: integration
title: jd-sep · capabilities · TRD-批次6-j…
domain: sep
tags:
- capabilities
- TRD-批次6-jd-sep
- sep
- jd-sep:capabilities#TRD-批次6-jd-sep
summary: '[TRD-批次6-jd-sep] - TRD-2026-H1-13引凤京豆改造要求sep-soa/sep-client与fin-point-mall共同禁止引凤商品兑换；前端、老商城和新商城需保持同一“不可兑换”口径(来源:TRD-2026-H1-13-引凤京豆改造)。
  - TRD-2026-H1-26积分商城Don…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/capabilities.md#TRD-批次6-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:capabilities#TRD-批次6-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/capabilities.md
  legacy_line: 50
  legacy_end_line: 55
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · capabilities · TRD-批次6-j…

## 定义
[TRD-批次6-jd-sep] - TRD-2026-H1-13引凤京豆改造要求sep-soa/sep-client与fin-point-mall共同禁止引凤商品兑换；前端、老商城和新商城需保持同一“不可兑换”口径(来源:TRD-2026-H1-13-引凤京豆改造)。 - TRD-2026-H1-26积分商城Don…

## 结构
#### [TRD-批次6-jd-sep]

- TRD-2026-H1-13引凤京豆改造要求sep-soa/sep-client与fin-point-mall共同禁止引凤商品兑换；前端、老商城和新商城需保持同一“不可兑换”口径(来源:TRD-2026-H1-13-引凤京豆改造)。
- TRD-2026-H1-26积分商城DongBoot升级覆盖Client、Shop、man、Mq、Soa、Worker六类应用，并要求Client和Soa的兑换、取消兑换接入BizLog；兑换能力改动需同步检查BizLog是否覆盖新老商城转发(来源:TRD-2026-H1-26-积分商城DongBoot系分)。
- TRD-2026-H2-6 dongdal升级要求sepsoa接入dongdal数据源，并保留主数据源、sequenceDataSource、dwDataSource及必要从数据源；商城兑换链路数据库切换不能删除启动仍依赖的数据源(来源:TRD-2026-H2-6-dongdal升级设计)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/capabilities.md#TRD-批次6-jd-sep` |
