---
schema_version: 1
id: COMMON-RULE-135
type: business-rule
title: thinking-patterns-framework · 消费写…
domain: common
tags:
- thinking-patterns-framework
- 消费写类输出范式
- common
- common:thinking-patterns-framework.md#消费写类输出范式
summary: 消费写类输出范式
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#消费写类输出范式
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#消费写类输出范式
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 417
  legacy_end_line: 427
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 消费写类输出范式
  conclusion: 消费写类输出范式
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 消费写…

## 定义
消费写类输出范式

## 结构
##### 消费写类输出范式

❌ **坏**（"按规则扣减"，幂等和顺序全靠猜）：
> 兑换时扣积分扣库存，失败回滚。

✅ **好**（幂等键+扣减顺序表）：
> 幂等键：pin+商品id+订单号（重复请求返首次结果）。
> | 资源 | 扣减顺序 | 回滚退还顺序 |
> |------|---------|------------|
> | 积分+库存 | 先占库存后扣积分 | 逆序退还 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#消费写类输出范式` |
