---
schema_version: 1
id: FINANCE-RULE-606
type: business-rule
title: CN1 扣减顺序模式
domain: finance
tags:
- CN1
- 扣减顺序模式多资源
- 积分
- 库存
- 多权益
- 先扣谁
- 每种场景的扣减模式是否都明确指派
- finance
summary: 多资源（积分/库存/多权益）先扣谁？每种场景的扣减模式是否都明确指派？新类型用哪种？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#消费/核销类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-CN1
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 103
  legacy_end_line: 103
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 多资源（积分/库存/多权益）先扣谁？每种场景的扣减模式是否都明确指派？新类型用哪种？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN1 扣减顺序模式

## 定义
多资源（积分/库存/多权益）先扣谁？每种场景的扣减模式是否都明确指派？新类型用哪种？

## 结构
| CN1 | 扣减顺序模式 | 多资源（积分/库存/多权益）先扣谁？每种场景的扣减模式是否都明确指派？新类型用哪种？ | 资源扣错/新类型无模式默认报错 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |
