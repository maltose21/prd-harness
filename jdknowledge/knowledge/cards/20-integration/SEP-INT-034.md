---
schema_version: 1
id: SEP-INT-034
type: integration
title: jposMiddleware · responsibilities…
domain: sep
tags:
- responsibilities
- 做什么
- sep
- jposMiddleware:responsibilities#做什么
summary: 做什么 - 作为中间层封装京豆抵扣规则、过期查询、逆向发放数量查询和活动规则 RPC。 - 适配普通豆过期查询、渠道/规则表达式查询、退豆查询等老服务。 - 在多系统间提供防腐和统一异常/缓存处理。
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jposMiddleware:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jposMiddleware
  upstream: jposMiddleware
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · responsibilities…

## 定义
做什么 - 作为中间层封装京豆抵扣规则、过期查询、逆向发放数量查询和活动规则 RPC。 - 适配普通豆过期查询、渠道/规则表达式查询、退豆查询等老服务。 - 在多系统间提供防腐和统一异常/缓存处理。

## 结构
#### 做什么

- 作为中间层封装京豆抵扣规则、过期查询、逆向发放数量查询和活动规则 RPC。
- 适配普通豆过期查询、渠道/规则表达式查询、退豆查询等老服务。
- 在多系统间提供防腐和统一异常/缓存处理。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/responsibilities.md#做什么` |
