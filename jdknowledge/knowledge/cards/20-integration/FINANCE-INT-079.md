---
schema_version: 1
id: FINANCE-INT-079
type: integration
title: newadmin.jpos · capabilities · TR…
domain: finance
tags:
- capabilities
- TRD-批次4-newadmin.jpos
- finance
- newadmin.jpos:capabilities#TRD-批次4-newadmin.jpos
summary: '[TRD-批次4-newadmin.jpos] - TRD-2025-Q1-06能力：活动/豆池创建页需要展示并提交四级成本归属，新老数据兼容验证通过后才能回滚或放量。 - TRD-2025-Q2-27能力：运营后台文件上传支持重复pin白名单式入口，上传、OSS落档、读取pin列表和规则保存必须串成同一业务链路。…'
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/capabilities.md#TRD-批次4-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: newadmin.jpos:capabilities#TRD-批次4-newadmin.jpos
  legacy_type: section
  legacy_path: applications/newadmin.jpos/system_facts/capabilities.md
  legacy_line: 32
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: newadmin.jpos
  upstream: newadmin.jpos
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# newadmin.jpos · capabilities · TR…

## 定义
[TRD-批次4-newadmin.jpos] - TRD-2025-Q1-06能力：活动/豆池创建页需要展示并提交四级成本归属，新老数据兼容验证通过后才能回滚或放量。 - TRD-2025-Q2-27能力：运营后台文件上传支持重复pin白名单式入口，上传、OSS落档、读取pin列表和规则保存必须串成同一业务链路。…

## 结构
#### [TRD-批次4-newadmin.jpos]

- TRD-2025-Q1-06能力：活动/豆池创建页需要展示并提交四级成本归属，新老数据兼容验证通过后才能回滚或放量。
- TRD-2025-Q2-27能力：运营后台文件上传支持重复pin白名单式入口，上传、OSS落档、读取pin列表和规则保存必须串成同一业务链路。
- TRD-2026-H1-10能力：DMS查询入口合并历史分支后保留日常消息推送查询、年底消息推送查询和用户积分查询三类运营查询。
- TRD-2026-H1-21能力：活动创建支持选择MKT编号子任务、显示是否接入UMC和一二三级费效，并将选择结果传给后端持久化。
- TRD-2025-Q1-24能力：运营平台需接入权限管理系统和敏感API鉴权，长安任务单是治理入口而非业务审核替代品。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/capabilities.md#TRD-批次4-newadmin.jpos` |
