---
schema_version: 1
id: FINANCE-RULE-039
type: business-rule
title: error-codes · P-0xxx 通用请求
domain: finance
tags:
- error-codes
- P-0xxx 通用请求
- finance
- finance:error-codes.md#P-0xxx 通用请求
summary: P-0xxx 通用请求
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-0xxx 通用请求
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#P-0xxx 通用请求
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 16
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: P-0xxx 通用请求
  conclusion: P-0xxx 通用请求
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · P-0xxx 通用请求

## 定义
P-0xxx 通用请求

## 结构
#### P-0xxx 通用请求

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-0000 | 请求成功 | 请求成功 |
| P-0001 | 重复请求 | 重复请求 |
| P-0002 | 入参异常 | 入参异常 |
| P-0003 | 分布式锁竞争失败 | 分布式锁竞争失败（MQ 消费抢锁失败降噪不记 UMP，2026-09 新增）|
| P-0004 | 未授权应用 | 未授权应用 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-0xxx 通用请求` |
