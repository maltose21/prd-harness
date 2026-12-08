---
schema_version: 1
id: EXCHANGE-RULE-001
type: business-rule
title: 统一入口
domain: exchange
tags:
- 兑换
- 用户
- 商家
- 运营
- 内部系统的兑换请求都先到积分商城枢纽
- 由枢纽决定走哪条链路
- exchange
- exchange-business-rules-001
summary: 用户/商家/运营/内部系统的兑换请求都先到积分商城枢纽，由枢纽决定走哪条链路；不存在"用户直接进新系统"
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#兑换两链路分流规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-001
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 16
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 兑换两链路分流规则
  conclusion: 用户/商家/运营/内部系统的兑换请求都先到积分商城枢纽，由枢纽决定走哪条链路；不存在"用户直接进新系统"
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 统一入口

## 定义
用户/商家/运营/内部系统的兑换请求都先到积分商城枢纽，由枢纽决定走哪条链路；不存在"用户直接进新系统"

## 结构
| 统一入口 | 用户/商家/运营/内部系统的兑换请求都先到积分商城枢纽，由枢纽决定走哪条链路；**不存在"用户直接进新系统"** | `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#兑换两链路分流规则` |
