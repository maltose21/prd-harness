---
schema_version: 1
id: FINANCE-RULE-642
type: business-rule
title: STK8 多维度库存
domain: finance
tags:
- STK8
- 多维度库存库存按
- SKU
- SPU
- 活动
- 店铺
- 仓
- finance
summary: 库存按 SKU / SPU / 活动 / 店铺 / 仓·区域 哪个维度管理？ "活动库存 vs 基础库存"就是多维度 ，口径混乱是 bug 根因之一；同一商品多活动共享还是各自独立库存？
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
  legacy_id: finance-factor-STK8
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 217
  legacy_end_line: 217
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 库存按 SKU / SPU / 活动 / 店铺 / 仓·区域 哪个维度管理？ "活动库存 vs 基础库存"就是多维度 ，口径混乱是 bug 根因之一；同一商品多活动共享还是各自独立库存？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK8 多维度库存

## 定义
库存按 SKU / SPU / 活动 / 店铺 / 仓·区域 哪个维度管理？ "活动库存 vs 基础库存"就是多维度 ，口径混乱是 bug 根因之一；同一商品多活动共享还是各自独立库存？

## 结构
| STK8 | 多维度库存 | 库存按 SKU / SPU / 活动 / 店铺 / 仓·区域 哪个维度管理？**"活动库存 vs 基础库存"就是多维度**，口径混乱是 bug 根因之一；同一商品多活动共享还是各自独立库存？ | 库存口径混乱 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
