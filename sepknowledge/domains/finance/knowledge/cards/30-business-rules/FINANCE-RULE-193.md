---
schema_version: 1
id: FINANCE-RULE-193
type: business-rule
title: P-4008 经营结构类型不支持
domain: finance
tags:
- P-4008
- '4008'
- 经营结构类型不支持经营结构类型只能是
- 或
- 单店
- 多级
- finance
- finance-EC-P-4008-L186
summary: 经营结构类型不支持｜用户提示：经营结构类型只能是 1 或 2，1-单店，2-多级
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-P-4008-L186
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 186
  legacy_end_line: 186
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
  conclusion: 经营结构类型不支持｜用户提示：经营结构类型只能是 1 或 2，1-单店，2-多级
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-4008 经营结构类型不支持

## 定义
经营结构类型不支持｜用户提示：经营结构类型只能是 1 或 2，1-单店，2-多级

## 结构
| P-4008 | 经营结构类型不支持 | 经营结构类型只能是 1 或 2，1-单店，2-多级 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿` |
