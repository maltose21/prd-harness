---
schema_version: 1
id: WARESTOCK-RULE-027
type: business-rule
title: 定时追加库存任务 — 批量选品
domain: ware-stock
tags:
- 商品库存
- 批量创建前可先按活动商品列表
- 一次最多
- '100'
- 个
- 查询可追加商品
- ware-stock
- ware-stock-business-rules-027
summary: 批量创建前可先按活动商品列表（一次最多 100 个）查询可追加商品：只返回进行中/未开始活动的商品，未命中清单回显；返回当前可追加数量（=可用库存−预占库存）与商品定位信息（创建时原样回传）
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-027
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 40
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 批量创建前可先按活动商品列表（一次最多 100 个）查询可追加商品：只返回进行中/未开始活动的商品，未命中清单回显；返回当前可追加数量（=可用库存−预占库存）与商品定位信息（创建时原样回传）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存任务 — 批量选品

## 定义
批量创建前可先按活动商品列表（一次最多 100 个）查询可追加商品：只返回进行中/未开始活动的商品，未命中清单回显；返回当前可追加数量（=可用库存−预占库存）与商品定位信息（创建时原样回传）

## 结构
| 定时追加库存任务 — 批量选品 | 批量创建前可先按活动商品列表（一次最多 100 个）查询可追加商品：只返回进行中/未开始活动的商品，未命中清单回显；返回当前可追加数量（=可用库存−预占库存）与商品定位信息（创建时原样回传） | `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
