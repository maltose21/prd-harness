---
schema_version: 1
id: FINANCE-RULE-594
type: business-rule
title: TR10 传标历史空值兜底
domain: finance
tags:
- TR10
- 传标历史空值兜底存量活动商品的标为空时按新逻辑还是老逻辑走
- 刷历史会不会炸存量订单
- finance
- finance-factor-TR10
summary: 存量活动商品的标为空时按新逻辑还是老逻辑走？刷历史会不会炸存量订单？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-TR10
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
  conclusion: 存量活动商品的标为空时按新逻辑还是老逻辑走？刷历史会不会炸存量订单？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TR10 传标历史空值兜底

## 定义
存量活动商品的标为空时按新逻辑还是老逻辑走？刷历史会不会炸存量订单？

## 结构
| TR10 | 传标历史空值兜底 | 存量活动商品的标为空时按新逻辑还是老逻辑走？刷历史会不会炸存量订单？ | 历史活动行为突变 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★` |
