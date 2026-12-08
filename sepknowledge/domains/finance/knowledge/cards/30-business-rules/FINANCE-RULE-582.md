---
schema_version: 1
id: FINANCE-RULE-582
type: business-rule
title: system-overview · 交易/履约系统
domain: finance
tags:
- system-overview
- 交易/履约系统
- finance
- finance:system-overview.md#交易/履约系统
summary: 交易/履约系统
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#交易/履约系统
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#交易/履约系统
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 136
  legacy_end_line: 144
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 交易/履约系统
  conclusion: 交易/履约系统
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 交易/履约系统

## 定义
交易/履约系统

## 结构
##### 交易/履约系统

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| 京东支付平台 | 混合支付链接生成；现金侧走主站黄金收银台，积分商城从不发起现金退款 | RPC |
| 混合支付网关 | 积分+现金混合支付 | RPC |
| ERP 系统 | 订单履约（完成/取消/自营出库/POP 出库/退款/对账）| MQ（6 类消息；jd-sep 与 fin-pm 并行各自监听）|
| 权益中心 | 权益商品领取/核销/过期通知 | RPC + MQ |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#交易/履约系统` |
