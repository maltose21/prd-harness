---
schema_version: 1
id: POINTPAY-RULE-026
type: business-rule
title: 业务方发豆预算池
domain: point-pay
tags:
- 积分支付
- 业务方为发豆预留的额度池
- 防超发
- point-pay
- point-pay-responsibilities-002
summary: 业务方为发豆预留的额度池（防超发）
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
  legacy_id: point-pay-responsibilities-002
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  arch: multi
  rule_type: rule
  trigger: 两层余额必须区分（写 PRD 谈「积分/京豆余额」时先判属哪一层）
  conclusion: 业务方为发豆预留的额度池（防超发）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 业务方发豆预算池

## 定义
业务方为发豆预留的额度池（防超发）

## 结构
| 业务方发豆预算池 | 业务方为发豆预留的额度池（防超发） | 京豆运营平台侧 `[arch:multi]` | **最终一致**：只减不加（无充值入口）、异步跑批、账面与缓存按约每 10 秒比对 | 京豆运营平台 `[from:代码 jpos.work / newadmin.jpos 维护 businessaccounts]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#两层余额必须区分（写 PRD 谈「积分/京豆余额」时先判属哪一层）` |
