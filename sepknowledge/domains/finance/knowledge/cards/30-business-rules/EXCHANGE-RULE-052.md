---
schema_version: 1
id: EXCHANGE-RULE-052
type: business-rule
title: PLUS 异业权益
domain: exchange
tags:
- 兑换
- PLUS
- COOPERATOR
- 类型码
- '29'
- exchange
- exchange-business-rules-052
summary: PLUS COOPERATOR / 类型码 29
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#权益处理器清单（9 种，按商品类型路由）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-052
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 153
  legacy_end_line: 153
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 权益处理器清单（9 种，按商品类型路由）
  conclusion: PLUS COOPERATOR / 类型码 29
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# PLUS 异业权益

## 定义
PLUS COOPERATOR / 类型码 29

## 结构
| PLUS 异业权益 | PLUS_COOPERATOR / 类型码 29 | 仅成功后可取消 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#权益处理器清单（9 种，按商品类型路由）` |
