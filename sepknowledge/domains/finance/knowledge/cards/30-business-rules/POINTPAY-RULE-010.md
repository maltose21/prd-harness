---
schema_version: 1
id: POINTPAY-RULE-010
type: business-rule
title: 扣减在兑换事务内
domain: point-pay
tags:
- 积分支付
- 积分扣减是兑换提交事务的一步
- 扣减成功才继续履约
- 失败则整笔兑换按既定顺序回滚
- 见兑换模块
- Saga
- point-pay
- point-pay-business-rules-010
summary: 积分扣减是兑换提交事务的一步：扣减成功才继续履约，失败则整笔兑换按既定顺序回滚（见兑换模块 Saga）
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分扣减与回滚规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-002
fields:
  legacy_id: point-pay-business-rules-010
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 积分扣减与回滚规则
  conclusion: 积分扣减是兑换提交事务的一步：扣减成功才继续履约，失败则整笔兑换按既定顺序回滚（见兑换模块 Saga）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣减在兑换事务内

## 定义
积分扣减是兑换提交事务的一步：扣减成功才继续履约，失败则整笔兑换按既定顺序回滚（见兑换模块 Saga）

## 结构
| 扣减在兑换事务内 | 积分扣减是兑换提交事务的一步：扣减成功才继续履约，失败则整笔兑换按既定顺序回滚（见兑换模块 Saga） | `[arch:fin-point-mall]` | R002 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分扣减与回滚规则` |

关联卡：
- `FINANCE-RULE-002`
