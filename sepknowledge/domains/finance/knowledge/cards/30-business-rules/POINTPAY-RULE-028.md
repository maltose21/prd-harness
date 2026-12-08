---
schema_version: 1
id: POINTPAY-RULE-028
type: business-rule
title: 积分余额对外门面（发放/扣减/查询/回滚统一入口）
domain: point-pay
tags:
- 积分支付
- point-pay
- point-pay-responsibilities-004
summary: 积分余额对外门面（发放/扣减/查询/回滚统一入口） [arch:jifen-soa] 积分商城各系统经此门面转交账本，门面自身不持余额 [from:代码]
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#系统归属（按能力行内标注）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-004
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  arch: jifen-soa
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: 积分余额对外门面（发放/扣减/查询/回滚统一入口） [arch:jifen-soa] 积分商城各系统经此门面转交账本，门面自身不持余额 [from:代码]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分余额对外门面（发放/扣减/查询/回滚统一入口）

## 定义
积分余额对外门面（发放/扣减/查询/回滚统一入口） [arch:jifen-soa] 积分商城各系统经此门面转交账本，门面自身不持余额 [from:代码]

## 结构
| 积分余额对外门面（发放/扣减/查询/回滚统一入口） | `[arch:jifen-soa]` | 积分商城各系统经此门面转交账本，门面自身不持余额 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
