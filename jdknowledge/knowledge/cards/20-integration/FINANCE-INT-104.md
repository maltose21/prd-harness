---
schema_version: 1
id: FINANCE-INT-104
type: integration
title: pop-bean · capabilities · TRD-批次4…
domain: finance
tags:
- capabilities
- TRD-批次4-pop-bean
- finance
- pop-bean:capabilities#TRD-批次4-pop-bean
summary: '[TRD-批次4-pop-bean] - TRD-2025-其他-pop切ducc能力：POP核心服务接入DUCC并支持随时切换两种配置中间件，配置空间为pop-bean。 - TRD-2025-其他-pop大表治理能力：POP核心支持历史ES流水和历史DB流水分开清理，并分别告警。
  - TRD-2025-其他-po…'
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/capabilities.md#TRD-批次4-pop-bean
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean:capabilities#TRD-批次4-pop-bean
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/capabilities.md
  legacy_line: 34
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: pop-bean
  upstream: pop-bean
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · capabilities · TRD-批次4…

## 定义
[TRD-批次4-pop-bean] - TRD-2025-其他-pop切ducc能力：POP核心服务接入DUCC并支持随时切换两种配置中间件，配置空间为pop-bean。 - TRD-2025-其他-pop大表治理能力：POP核心支持历史ES流水和历史DB流水分开清理，并分别告警。 - TRD-2025-其他-po…

## 结构
#### [TRD-批次4-pop-bean]

- TRD-2025-其他-pop切ducc能力：POP核心服务接入DUCC并支持随时切换两种配置中间件，配置空间为pop-bean。
- TRD-2025-其他-pop大表治理能力：POP核心支持历史ES流水和历史DB流水分开清理，并分别告警。
- TRD-2025-其他-pop大表治理能力：发豆数统计可按计划在ES与数据库间切换，便于大表治理期间降压。
- TRD-2025-其他-pop监控治理能力：核心发豆链路具备MQ失败、重试失败、余额回滚三类业务告警。
- TRD-2026-H2-14能力：用户中心下线期间POP核心需盘点用户信息/风控依赖，避免老用户中心接口继续被核心链路调用。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/capabilities.md#TRD-批次4-pop-bean` |
