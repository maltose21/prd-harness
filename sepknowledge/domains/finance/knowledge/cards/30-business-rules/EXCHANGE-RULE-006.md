---
schema_version: 1
id: EXCHANGE-RULE-006
type: business-rule
title: 幂等性
domain: exchange
tags:
- 兑换
- 相同请求标识不重复创建兑换单
- 重复请求返回已有兑换单
- exchange
- exchange-business-rules-006
summary: 相同请求标识不重复创建兑换单，重复请求返回已有兑换单
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-001
fields:
  legacy_id: exchange-business-rules-006
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 28
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: 相同请求标识不重复创建兑换单，重复请求返回已有兑换单
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 幂等性

## 定义
相同请求标识不重复创建兑换单，重复请求返回已有兑换单

## 结构
| 幂等性 | 相同请求标识不重复创建兑换单，重复请求返回已有兑换单 | `[arch:fin-point-mall]` | R001 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |

关联卡：
- `FINANCE-RULE-001`
