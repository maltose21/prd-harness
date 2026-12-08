---
schema_version: 1
id: TRANSFERGIFT-RULE-013
type: business-rule
title: transfer-gift · 模块概述
domain: transfer-gift
tags:
- 模块概述
- transfer-gift
- transfer-gift:模块概述
summary: 模块概述 - 职责 ：管理购物卡转赠/送礼的全流程（发起→核销→下单→收礼/过期退回） - 服务对象 ：送礼前端、收礼通知 - 核心输入 ：发起者pin、接收者信息、卡MID、转赠金额 - 核心输出 ：转赠订单状态、收礼/退回结果
confidence: tentative
source_refs:
- knowledge/product-facts/transfer-gift.md#模块概述
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:模块概述
  legacy_type: section
  legacy_path: product-facts/transfer-gift.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模块概述
  conclusion: 模块概述 - 职责 ：管理购物卡转赠/送礼的全流程（发起→核销→下单→收礼/过期退回） - 服务对象 ：送礼前端、收礼通知 - 核心输入 ：发起者pin、接收者信息、卡MID、转赠金额 - 核心输出 ：转赠订单状态、收礼/退回结果
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 模块概述

## 定义
模块概述 - 职责 ：管理购物卡转赠/送礼的全流程（发起→核销→下单→收礼/过期退回） - 服务对象 ：送礼前端、收礼通知 - 核心输入 ：发起者pin、接收者信息、卡MID、转赠金额 - 核心输出 ：转赠订单状态、收礼/退回结果

## 结构
#### 模块概述
- **职责**：管理购物卡转赠/送礼的全流程（发起→核销→下单→收礼/过期退回）
- **服务对象**：送礼前端、收礼通知
- **核心输入**：发起者pin、接收者信息、卡MID、转赠金额
- **核心输出**：转赠订单状态、收礼/退回结果

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/transfer-gift.md#模块概述` |
