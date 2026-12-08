---
schema_version: 1
id: CLAIMFUND-INT-002
type: integration
title: claim-fund · 上下游依赖
domain: claim-fund
tags:
- 上下游依赖
- claim-fund
- claim-fund:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 ------ ---------- --------- 下游 XBP审批系统 创建审批/查询/搜索 下游 备查系统 查询备查资金 + 消息交互 下游 台账系统 查询台账订单状态 消息 KA系统
  接收审核结果 消息 备查系统 发送认领单 / 接收结果
confidence: tentative
source_refs:
- knowledge/product-facts/claim-fund.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: claim-fund:上下游依赖
  legacy_type: section
  legacy_path: product-facts/claim-fund.md
  legacy_line: 30
  legacy_end_line: 39
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 ------ ---------- --------- 下游 XBP审批系统 创建审批/查询/搜索 下游 备查系统 查询备查资金 + 消息交互 下游 台账系统 查询台账订单状态 消息 KA系统 接收审核结果 消息 备查系统 发送认领单 / 接收结果

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 |
|------|----------|---------|
| 下游 | XBP审批系统 | 创建审批/查询/搜索 |
| 下游 | 备查系统 | 查询备查资金 + 消息交互 |
| 下游 | 台账系统 | 查询台账订单状态 |
| 消息 | KA系统 | 接收审核结果 |
| 消息 | 备查系统 | 发送认领单 / 接收结果 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/claim-fund.md#上下游依赖` |
