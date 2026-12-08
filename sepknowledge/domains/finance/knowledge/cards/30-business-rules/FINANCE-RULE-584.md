---
schema_version: 1
id: FINANCE-RULE-584
type: business-rule
title: system-overview · 风控/安全（多套风控分层并存）
domain: finance
tags:
- system-overview
- 风控/安全（多套风控分层并存）
- finance
- finance:system-overview.md#风控/安全（多套风控分层并存）
summary: 风控/安全（多套风控分层并存）
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#风控/安全（多套风控分层并存）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#风控/安全（多套风控分层并存）
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 155
  legacy_end_line: 165
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 风控/安全（多套风控分层并存）
  conclusion: 风控/安全（多套风控分层并存）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 风控/安全（多套风控分层并存）

## 定义
风控/安全（多套风控分层并存）

## 结构
##### 风控/安全（多套风控分层并存）

> 旧"风控服务 仅 jd-sep 侧"已废弃。各系统各有一套风控，层次不同。[from:代码]

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| jd-sep 返利风控 [arch:jd-sep] | 积分渠道返利场景风控校验 | RPC |
| fin-pm 权益层风控 [arch:fin-point-mall] | 新架构兑换 4 类风控（配置 + 白名单）| 内部调用 |
| sep-score 风控 [arch:point-shop-sep-score] | 积分发放 SaaS 中台自有风控规则 + 黑名单 | 内部调用 |
| 通兑风控 [arch:point-shop-sep] | 跨事业群通兑清算门控（正常/延迟/拦截），调 sep-score 风控 | RPC |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#风控/安全（多套风控分层并存）` |
