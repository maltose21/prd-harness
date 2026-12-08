---
schema_version: 1
id: FINANCE-INT-049
type: integration
title: jingbean-core · events · TRD-批次3-…
domain: finance
tags:
- events
- TRD-批次3-jingbean-core
- finance
- jingbean-core:events#TRD-批次3-jingbean-core
summary: '[TRD-批次3-jingbean-core] - TRD-2026-H2-12-扣豆空回滚：prepare/rollback不是普通MQ事件，但应按TCC两阶段事件看待，同一 txId 的先后顺序决定是否写空回滚标记。 -
  TRD-2026-H2-8-core回滚故障复盘：统一支付申请回滚时若扣豆事务未提交，应返回…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/events.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:events#TRD-批次3-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/events.md
  legacy_line: 12
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jingbean-core
  upstream: jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · events · TRD-批次3-…

## 定义
[TRD-批次3-jingbean-core] - TRD-2026-H2-12-扣豆空回滚：prepare/rollback不是普通MQ事件，但应按TCC两阶段事件看待，同一 txId 的先后顺序决定是否写空回滚标记。 - TRD-2026-H2-8-core回滚故障复盘：统一支付申请回滚时若扣豆事务未提交，应返回…

## 结构
#### [TRD-批次3-jingbean-core]

- TRD-2026-H2-12-扣豆空回滚：prepare/rollback不是普通MQ事件，但应按TCC两阶段事件看待，同一`txId`的先后顺序决定是否写空回滚标记。
- TRD-2026-H2-8-core回滚故障复盘：统一支付申请回滚时若扣豆事务未提交，应返回“当前不可回滚/可重试”类结果，由上游重试驱动最终状态。
- TRD-2026-H1-7-回滚接口新架构：回滚新方法需要配置调用量、成功率、耗时和错误日志监控，关键日志包含`JingBeanJsfFacadeImpl.rollbackBeans error,pin=`。
- TRD-2025-Q4-抵扣问题修复：抵扣计算与拆分链路的监控关注`sdk.monitor.beanDeductionRuleService.deductionRuleCalcAndSplit`，发布后需核对调用成功率。
- TRD-2026-H1-31-优惠券风控上线：优惠券风控接入本身不新增本仓MQ，但会改变失败前置拦截和后续回滚任务触发概率。
- TRD-2025-Q3-2-挽单改单上线：挽单/修改订单场景未新增本仓MQ，PRD应把异步补偿写为外部链路而非本仓事件承诺。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/events.md#TRD-批次3-jingbean-core` |
