---
schema_version: 1
id: FINANCE-RULE-078
type: business-rule
title: jingbean-binlake · business-rules…（3）
domain: finance
tags:
- business-rules
- TRD-批次5-jingbean-binlake
- finance
- jingbean-binlake:business-rules#TRD-批次5-jingbean-binlake
summary: '[TRD-批次5-jingbean-binlake] - [jingbean-binlake-R007] ExpiredTaskServiceImpl.insert :用户营销豆过期任务表按pin+years唯一索引去重，重复插入应记录并跳过，不能持续抛错阻断订阅消费(来源:TRD-2025-Q3-21-binlak…'
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/business-rules.md#TRD-批次5-jingbean-binlake
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake:business-rules#TRD-批次5-jingbean-binlake
  legacy_type: section
  legacy_path: applications/jingbean-binlake/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-binlake
  rule_type: section
  trigger: TRD-批次5-jingbean-binlake
  conclusion: '[TRD-批次5-jingbean-binlake] - [jingbean-binlake-R007] ExpiredTaskServiceImpl.insert :用户营销豆过期任务表按pin+years唯一索引去重，重复插入应记录并跳过，不能持续抛错阻断订阅消费(来源:TRD-2025-Q3-21-binlak…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-binlake · business-rules…（3）

## 定义
[TRD-批次5-jingbean-binlake] - [jingbean-binlake-R007] ExpiredTaskServiceImpl.insert :用户营销豆过期任务表按pin+years唯一索引去重，重复插入应记录并跳过，不能持续抛错阻断订阅消费(来源:TRD-2025-Q3-21-binlak…

## 结构
#### [TRD-批次5-jingbean-binlake]

- [jingbean-binlake-R007] `ExpiredTaskServiceImpl.insert`:用户营销豆过期任务表按pin+years唯一索引去重，重复插入应记录并跳过，不能持续抛错阻断订阅消费(来源:TRD-2025-Q3-21-binlake唯一键冲突,代码已验证ExpiredTaskServiceImpl.insert,last_verified:2026-09-06)。
- [jingbean-binlake-R008] `MarketingbeanBalanceBinlakeMqMessageListener.handleMessage`:营销豆余额binlake消息按pin、id、end_time解析后写过期任务并更新上限缓存，过期通知不能绕过该异步入口(来源:TRD-2025-Q2-7-plus过期通知,代码已验证MarketingbeanBalanceBinlakeMqMessageListener.handleMessage,last_verified:2026-09-06)。
- [jingbean-binlake-R009] `BinLakeMqListener.onMessage`:binlake消费基类负责批量反序列化并分发insert/update/delete，新增日志留痕或订阅要保留异常抛出语义(来源:TRD-其他-010-日志留痕,代码已验证BinLakeMqListener.onMessage,last_verified:2026-09-06)。
- [jingbean-binlake-R010] `ExpiredTaskServiceImpl.queryExpiredTask`:写过期任务前需先按pin/year查询已存在记录，避免`expired_task_0710`唯一键冲突反复触发(来源:TRD-2025-Q3-21-binlake唯一键冲突,代码已验证ExpiredTaskServiceImpl.queryExpiredTask,last_verified:2026-09-06)。
- [jingbean-binlake-R011] `MarketingbeanBalanceBinlakeMqMessageListener.updateLimit`:营销豆余额binlake更新事件会刷新用户上限缓存，过期通知依赖该缓存与任务表一致(来源:TRD-2025-Q2-7-plus过期通知,代码已验证MarketingbeanBalanceBinlakeMqMessageListener.updateLimit,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/business-rules.md#TRD-批次5-jingbean-binlake` |
