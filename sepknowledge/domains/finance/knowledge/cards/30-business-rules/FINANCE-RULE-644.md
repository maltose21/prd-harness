---
schema_version: 1
id: FINANCE-RULE-644
type: business-rule
title: STK10 存量脏数据修复（bug治理类必查）
domain: finance
tags:
- STK10
- 存量脏数据修复
- bug治理类必查
- 库存治理类
- bug
- 上线前
- 历史已为负
- finance
summary: 库存治理类 bug 上线前，历史已为负/被清零的脏数据如何一次性校准回正？修复口径（按流水重算 vs 人工核对）？修复与新逻辑上线的时序？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-STK10
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 219
  legacy_end_line: 219
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 库存治理类 bug 上线前，历史已为负/被清零的脏数据如何一次性校准回正？修复口径（按流水重算 vs 人工核对）？修复与新逻辑上线的时序？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK10 存量脏数据修复（bug治理类必查）

## 定义
库存治理类 bug 上线前，历史已为负/被清零的脏数据如何一次性校准回正？修复口径（按流水重算 vs 人工核对）？修复与新逻辑上线的时序？

## 结构
| STK10 | 存量脏数据修复（bug治理类必查）| 库存治理类 bug 上线前，历史已为负/被清零的脏数据如何一次性校准回正？修复口径（按流水重算 vs 人工核对）？修复与新逻辑上线的时序？ | 新逻辑上线但存量脏数据仍在，问题未根治 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
