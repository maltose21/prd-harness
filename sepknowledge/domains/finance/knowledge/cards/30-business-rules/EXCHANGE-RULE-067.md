---
schema_version: 1
id: EXCHANGE-RULE-067
type: business-rule
title: 积分扣减 / 回滚 · 京豆落账
domain: exchange
tags:
- 兑换
- exchange
- exchange-responsibilities-006
summary: →
confidence: tentative
source_refs:
- applications/exchange/knowledge/responsibilities.md#系统归属（按能力行内标注）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-responsibilities-006
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/responsibilities.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  arch: jifen-soa
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: →
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分扣减 / 回滚 · 京豆落账

## 定义
→

## 结构
| 积分扣减 / 回滚 · 京豆落账 | `[arch:jifen-soa]` → `[arch:jingbean-core]` | 扣减/回滚京豆时经京豆对外门面（jifen-soa）转调京豆余额账本（jingbean-core）落账——**不是"调外部积分系统"**；新链路统一走此门面，老链路在选到京豆渠道时同样走此门面 [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
