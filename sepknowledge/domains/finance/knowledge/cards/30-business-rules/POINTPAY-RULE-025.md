---
schema_version: 1
id: POINTPAY-RULE-025
type: business-rule
title: C 端用户积分（京豆）余额
domain: point-pay
tags:
- 积分支付
- 用户能花掉的豆
- 单位为豆
- 非元
- point-pay
- point-pay-responsibilities-001
summary: 用户能花掉的豆（单位为豆，非元）
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#两层余额必须区分（写 PRD 谈「积分/京豆余额」时先判属哪一层）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-001
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 34
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  arch: jingbean-core
  rule_type: rule
  trigger: 两层余额必须区分（写 PRD 谈「积分/京豆余额」时先判属哪一层）
  conclusion: 用户能花掉的豆（单位为豆，非元）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# C 端用户积分（京豆）余额

## 定义
用户能花掉的豆（单位为豆，非元）

## 结构
| C 端用户积分（京豆）余额 | 用户能花掉的豆（单位为豆，非元） | 京豆账本 `[arch:jingbean-core]` | 强一致（乐观锁扣减） | 京豆中台 | [from:代码 用户账户分表] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#两层余额必须区分（写 PRD 谈「积分/京豆余额」时先判属哪一层）` |
