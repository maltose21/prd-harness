---
schema_version: 1
id: EXCHANGE-RULE-021
type: business-rule
title: 权益确未发出 ⇒ 才回滚
domain: exchange
tags:
- 兑换
- 仅当权益
- 确实没有发出
- 发放前失败
- 确认未发放
- 时
- exchange
- exchange-business-rules-021
summary: 仅当权益确实没有发出（发放前失败 / 确认未发放）时，才触发常规补偿，回滚已扣的积分/限购/库存
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#关键不变式：权益发放成功后，兑换强制成功、不回滚
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-021
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 50
  legacy_end_line: 50
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 关键不变式：权益发放成功后，兑换强制成功、不回滚
  conclusion: 仅当权益确实没有发出（发放前失败 / 确认未发放）时，才触发常规补偿，回滚已扣的积分/限购/库存
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 权益确未发出 ⇒ 才回滚

## 定义
仅当权益确实没有发出（发放前失败 / 确认未发放）时，才触发常规补偿，回滚已扣的积分/限购/库存

## 结构
| 权益确未发出 ⇒ 才回滚 | 仅当权益**确实没有发出**（发放前失败 / 确认未发放）时，才触发常规补偿，回滚已扣的积分/限购/库存 | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#关键不变式：权益发放成功后，兑换强制成功、不回滚` |
