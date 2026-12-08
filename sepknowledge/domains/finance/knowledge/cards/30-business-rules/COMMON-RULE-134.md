---
schema_version: 1
id: COMMON-RULE-134
type: business-rule
title: thinking-patterns-framework · 状态流…
domain: common
tags:
- thinking-patterns-framework
- 状态流转类输出范式
- common
- common:thinking-patterns-framework.md#状态流转类输出范式
summary: 状态流转类输出范式
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#状态流转类输出范式
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#状态流转类输出范式
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 403
  legacy_end_line: 416
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 状态流转类输出范式
  conclusion: 状态流转类输出范式
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 状态流…

## 定义
状态流转类输出范式

## 结构
##### 状态流转类输出范式

❌ **坏**（散文埋状态机，研发要自己脑补状态图）：
> 兑换流程：下单→库存预占→积分扣减→履约→完成，异常时回滚。

✅ **好**（状态转移表，每态出路明确，终态标清）：
> | 状态 | 触发 | 下一状态 | 终态 | 失败去向 |
> |------|------|---------|------|---------|
> | 待提交 | 用户提交 | 兑换中 | 否 | — |
> | 兑换中 | 库存预占+积分扣减成功 | 兑换成功 | 是 | 预占失败→已失败(无补偿); 扣减失败→待回滚 |
> | 待回滚 | 释放预占+积分冲正 | 已回滚 | 是 | 补偿失败→人工介入 |
>
> 终态：兑换成功/已失败/已回滚。无悬空中间态。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#状态流转类输出范式` |
