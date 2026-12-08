---
schema_version: 1
id: JOBS-INT-022
type: integration
title: jingbean-data-work · responsibili…（4）
domain: jobs
tags:
- responsibilities
- TRD-批次5-jingbean-data-work
- jobs
- jingbean-data-work:responsibilities#TRD-批次5-jingbean-data-work
summary: '[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13 jingbean-data-work负责把发/扣接口调用方传入的系统标识转成可分析的domain口径。 - TRD-2025-Q3-19
  jingbean-data-work负责Spark任务升级、回归校验和升级问题排查，不改…'
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/responsibilities.md#TRD-批次5-jingbean-data-work
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:responsibilities#TRD-批次5-jingbean-data-work
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-data-work
  upstream: jingbean-data-work
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · responsibili…（4）

## 定义
[TRD-批次5-jingbean-data-work] - TRD-2025-Q2-13 jingbean-data-work负责把发/扣接口调用方传入的系统标识转成可分析的domain口径。 - TRD-2025-Q3-19 jingbean-data-work负责Spark任务升级、回归校验和升级问题排查，不改…

## 结构
#### [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13 jingbean-data-work负责把发/扣接口调用方传入的系统标识转成可分析的domain口径。
- TRD-2025-Q3-19 jingbean-data-work负责Spark任务升级、回归校验和升级问题排查，不改变业务归因口径。
- TRD-其他-KSA jingbean-data-work负责保留跨境交易流水字段并向下游统计/看板提供一致数据。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/responsibilities.md#TRD-批次5-jingbean-data-work` |
