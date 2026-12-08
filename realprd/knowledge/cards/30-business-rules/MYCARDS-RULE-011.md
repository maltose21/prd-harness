---
schema_version: 1
id: MYCARDS-RULE-011
type: business-rule
title: my-cards · 模块概述
domain: my-cards
tags:
- 模块概述
- my-cards
- my-cards:模块概述
summary: 模块概述 - 职责 ：提供用户维度的卡列表、详情、余额汇总、充值入口、用户协议管理 - 服务对象 ："我的京东"前端、App端 - 核心输入 ：用户pin（+ 卡类型过滤、分页参数） - 核心输出 ：卡汇总信息（各类型卡数量和总余额）、卡列表（分页）、卡详情（余额+交易明细+底图）、充值档位信息
confidence: tentative
source_refs:
- knowledge/product-facts/my-cards.md#模块概述
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:模块概述
  legacy_type: section
  legacy_path: product-facts/my-cards.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模块概述
  conclusion: 模块概述 - 职责 ：提供用户维度的卡列表、详情、余额汇总、充值入口、用户协议管理 - 服务对象 ："我的京东"前端、App端 - 核心输入 ：用户pin（+ 卡类型过滤、分页参数） - 核心输出 ：卡汇总信息（各类型卡数量和总余额）、卡列表（分页）、卡详情（余额+交易明细+底图）、充值档位信息
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 模块概述

## 定义
模块概述 - 职责 ：提供用户维度的卡列表、详情、余额汇总、充值入口、用户协议管理 - 服务对象 ："我的京东"前端、App端 - 核心输入 ：用户pin（+ 卡类型过滤、分页参数） - 核心输出 ：卡汇总信息（各类型卡数量和总余额）、卡列表（分页）、卡详情（余额+交易明细+底图）、充值档位信息

## 结构
#### 模块概述
- **职责**：提供用户维度的卡列表、详情、余额汇总、充值入口、用户协议管理
- **服务对象**："我的京东"前端、App端
- **核心输入**：用户pin（+ 卡类型过滤、分页参数）
- **核心输出**：卡汇总信息（各类型卡数量和总余额）、卡列表（分页）、卡详情（余额+交易明细+底图）、充值档位信息

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/my-cards.md#模块概述` |
