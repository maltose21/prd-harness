---
schema_version: 1
id: POINTPAY-RULE-009
type: business-rule
title: 回滚派生标识
domain: point-pay
tags:
- 积分支付
- 新链路回滚请求以兑换单标识加
- BACK
- 构造追溯标识
- 与扣减时的兑换单标识形成对应
- Saga
- point-pay
- point-pay-business-rules-009
summary: 新链路回滚请求以兑换单标识加 BACK 构造追溯标识，与扣减时的兑换单标识形成对应；Saga 回滚顺序不变
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分扣减与回滚规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-003
fields:
  legacy_id: point-pay-business-rules-009
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 34
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 积分扣减与回滚规则
  conclusion: 新链路回滚请求以兑换单标识加 BACK 构造追溯标识，与扣减时的兑换单标识形成对应；Saga 回滚顺序不变
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 回滚派生标识

## 定义
新链路回滚请求以兑换单标识加 BACK 构造追溯标识，与扣减时的兑换单标识形成对应；Saga 回滚顺序不变

## 结构
| 回滚派生标识 | 新链路回滚请求以兑换单标识加 `_BACK` 构造追溯标识，与扣减时的兑换单标识形成对应；Saga 回滚顺序不变 | `[arch:fin-point-mall]` | [from:代码] fin-point-mall @ `657e912e9` `ScoreParamConverter.java:40-46,68-82`；R003 |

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
- `FINANCE-RULE-003`
