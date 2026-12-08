---
schema_version: 1
id: EXCHANGE-RULE-002
type: business-rule
title: 白名单分流
domain: exchange
tags:
- 兑换
- 按
- 活动商品
- 是否在灰度白名单内分流
- 白名单外走老链路
- 白名单内转发新链路
- exchange
- exchange-business-rules-002
summary: 按「活动商品」是否在灰度白名单内分流：白名单外走老链路，白名单内转发新链路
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
  legacy_id: exchange-business-rules-002
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 17
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 兑换两链路分流规则
  conclusion: 按「活动商品」是否在灰度白名单内分流：白名单外走老链路，白名单内转发新链路
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 白名单分流

## 定义
按「活动商品」是否在灰度白名单内分流：白名单外走老链路，白名单内转发新链路

## 结构
| 白名单分流 | 按「活动商品」是否在灰度白名单内分流：白名单外走老链路，白名单内转发新链路 | `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#兑换两链路分流规则` |
