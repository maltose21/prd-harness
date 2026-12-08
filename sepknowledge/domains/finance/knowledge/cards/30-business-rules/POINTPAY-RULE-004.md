---
schema_version: 1
id: POINTPAY-RULE-004
type: business-rule
title: 余额权威在京豆账本
domain: point-pay
tags:
- 积分支付
- C
- 端用户京豆余额的唯一权威记账方是京豆账本
- 积分商城
- 调用方
- 京豆门面
- point-pay
- point-pay-business-rules-004
summary: C 端用户京豆余额的唯一权威记账方是京豆账本；积分商城（调用方）→ 京豆门面 → 京豆账本，逐层访问，不直接持有余额
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分（京豆）余额与账本规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-004
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  arch: jifen-soa
  rule_type: rule
  trigger: 积分（京豆）余额与账本规则
  conclusion: C 端用户京豆余额的唯一权威记账方是京豆账本；积分商城（调用方）→ 京豆门面 → 京豆账本，逐层访问，不直接持有余额
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 余额权威在京豆账本

## 定义
C 端用户京豆余额的唯一权威记账方是京豆账本；积分商城（调用方）→ 京豆门面 → 京豆账本，逐层访问，不直接持有余额

## 结构
| 余额权威在京豆账本 | C 端用户京豆余额的唯一权威记账方是京豆账本；积分商城（调用方）→ 京豆门面 → 京豆账本，逐层访问，不直接持有余额 | 调用方 → 门面 `[arch:jifen-soa]` → 账本 `[arch:jingbean-core]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分（京豆）余额与账本规则` |
