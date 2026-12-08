---
schema_version: 1
id: EXCHANGE-RULE-034
type: business-rule
title: 补偿固定顺序
domain: exchange
tags:
- 兑换
- 取消按
- 权益
- 积分
- 限购
- 库存
- exchange
- exchange-business-rules-034
summary: 取消按权益 → 积分 → 限购 → 库存 → 终态的固定顺序回退
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#正常路：兑换取消（Path B 新链路）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-003
fields:
  legacy_id: exchange-business-rules-034
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 104
  legacy_end_line: 104
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 正常路：兑换取消（Path B 新链路）
  conclusion: 取消按权益 → 积分 → 限购 → 库存 → 终态的固定顺序回退
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 补偿固定顺序

## 定义
取消按权益 → 积分 → 限购 → 库存 → 终态的固定顺序回退

## 结构
| 补偿固定顺序 | 取消按**权益 → 积分 → 限购 → 库存 → 终态**的固定顺序回退 | `[arch:fin-point-mall]` | R003, [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#正常路：兑换取消（Path B 新链路）` |

关联卡：
- `FINANCE-RULE-003`
