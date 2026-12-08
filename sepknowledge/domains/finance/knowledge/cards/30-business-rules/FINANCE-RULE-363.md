---
schema_version: 1
id: FINANCE-RULE-363
type: business-rule
title: error-codes · 2xxx 积分查询 / 积分体系
domain: finance
tags:
- error-codes
- 2xxx 积分查询 / 积分体系
- finance
- finance:error-codes.md#2xxx 积分查询 / 积分体系
summary: 2xxx 积分查询 / 积分体系
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#2xxx 积分查询 / 积分体系
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#2xxx 积分查询 / 积分体系
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 422
  legacy_end_line: 437
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2xxx 积分查询 / 积分体系
  conclusion: 2xxx 积分查询 / 积分体系
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 2xxx 积分查询 / 积分体系

## 定义
2xxx 积分查询 / 积分体系

## 结构
##### 2xxx 积分查询 / 积分体系

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 2001 | 没有查询到用户积分 | 没有查询到用户积分 |
| 2002 | 没有查询到用户积分明细 | 没有查询到用户积分明细 |
| 2003 | 没有查询到用户积分余额 | 没有查询到用户积分余额 |
| 2004 | 没有查询到用户手机号 | 没有查询到用户手机号 |
| 2005 | 积分发放计划不存在 | 积分发放计划不存在 |
| 2006 | 积分发放计划被禁用 | 积分发放计划被禁用 |
| 2007 | 积分计划已失效 | 积分计划已失效 |
| 2008 | 当前积分计划类型不支持领取 | 当前积分计划类型不支持领取 |
| 2009 | 任务超过领取次数限制 | 任务超过领取次数限制 |
| 2010 | 任务不存在 | 任务不存在 |
| 2011 | 没有查询到用户冻结积分明细 | 没有查询到用户冻结积分明细 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#2xxx 积分查询 / 积分体系` |
