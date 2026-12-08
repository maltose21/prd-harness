---
schema_version: 1
id: FINANCE-INT-045
type: integration
title: jingbean-core · capabilities · TR…
domain: finance
tags:
- capabilities
- TRD-批次3-jingbean-core
- finance
- jingbean-core:capabilities#TRD-批次3-jingbean-core
summary: '[TRD-批次3-jingbean-core] - TRD-2026-H1-7-回滚接口新架构要求消费侧补充“包装回滚接口”能力：对外服务新增回滚方法，本仓补齐试算接口影响面与回滚监控口径。 - TRD-2026-H2-12-扣豆空回滚补充TCC防悬挂能力：prepare与rollback围绕同一
  txId 互斥，空…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/capabilities.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-core:capabilities#TRD-批次3-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/capabilities.md
  legacy_line: 34
  legacy_end_line: 42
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

# jingbean-core · capabilities · TR…

## 定义
[TRD-批次3-jingbean-core] - TRD-2026-H1-7-回滚接口新架构要求消费侧补充“包装回滚接口”能力：对外服务新增回滚方法，本仓补齐试算接口影响面与回滚监控口径。 - TRD-2026-H2-12-扣豆空回滚补充TCC防悬挂能力：prepare与rollback围绕同一 txId 互斥，空…

## 结构
#### [TRD-批次3-jingbean-core]

- TRD-2026-H1-7-回滚接口新架构要求消费侧补充“包装回滚接口”能力：对外服务新增回滚方法，本仓补齐试算接口影响面与回滚监控口径。
- TRD-2026-H2-12-扣豆空回滚补充TCC防悬挂能力：prepare与rollback围绕同一`txId`互斥，空回滚标记阻止后到的扣豆一阶段继续执行。
- TRD-2026-H2-8-core回滚故障复盘补充异常回滚诊断能力：回滚查到不可见扣减流水时，需进一步判断扣豆事务提交状态再决定是否回滚。
- TRD-2025-Q3-2-挽单试算设计补充取消/改单场景能力：挽单只沉淀“试算利益点与前台展示”边界，不把订单修改流程整体归入本仓(业务描述未代码确认)。
- TRD-2025-Q4-抵扣问题修复补充4合1抵扣能力边界：本仓承接抵扣计算/拆分调用，抵扣规则配置本身归bean-deduction-rule。
- TRD-2026-H1-31-优惠券风控设计补充消费侧前置风控协同：风控应在领券/扣积分前拦截，避免失败后再触发大批量回滚。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/capabilities.md#TRD-批次3-jingbean-core` |
