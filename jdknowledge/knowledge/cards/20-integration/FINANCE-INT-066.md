---
schema_version: 1
id: FINANCE-INT-066
type: integration
title: marketingbeans · events · TRD-批次4…
domain: finance
tags:
- events
- TRD-批次4-marketingbeans
- finance
- marketingbeans:events#TRD-批次4-marketingbeans
summary: '[TRD-批次4-marketingbeans] - TRD-2025-Q1-04事件事实：扣豆请求落marketing detail task后由营销豆worker异步拉取执行，任务完成后删除任务记录。 - TRD-2025-Q2-28事件事实：回滚/扣除积压治理以任务状态、卡任务问题数据和worker吞吐监控为闭…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/events.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:events#TRD-批次4-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/events.md
  legacy_line: 21
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · events · TRD-批次4…

## 定义
[TRD-批次4-marketingbeans] - TRD-2025-Q1-04事件事实：扣豆请求落marketing detail task后由营销豆worker异步拉取执行，任务完成后删除任务记录。 - TRD-2025-Q2-28事件事实：回滚/扣除积压治理以任务状态、卡任务问题数据和worker吞吐监控为闭…

## 结构
#### [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04事件事实：扣豆请求落marketing_detail_task后由营销豆worker异步拉取执行，任务完成后删除任务记录。
- TRD-2025-Q2-28事件事实：回滚/扣除积压治理以任务状态、卡任务问题数据和worker吞吐监控为闭环，不新增对外同步承诺。
- TRD-2026-H1-4事件事实：蓝胖子下线后营销豆worker触发源切到DongSchedule，发布验证需同时看调度触发和业务执行日志。
- TRD-2026-H2-20事件事实：营销豆迁移自动任务每天03:00触发并覆盖1..24库，手动后门仅用于单库预验证。
- TRD-2026-H2-20事件事实：迁移删除死锁应进入告警/重试观察链路，结论是可自愈告警噪音而非用户资金变更事件。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/events.md#TRD-批次4-marketingbeans` |
