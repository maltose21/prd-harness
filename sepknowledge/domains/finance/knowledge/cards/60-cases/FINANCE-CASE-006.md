---
schema_version: 1
id: FINANCE-CASE-006
type: case
title: F-越界依赖（破坏半径★★★★★）
domain: finance
tags:
- F-越界依赖
- 需求动作的执行方不是积分商城
- finance
- finance-F-越界依赖
summary: 触发：需求动作的执行方不是积分商城；查法：拆需求动作→对照 cross-calls 依赖表 + XM-1~9 + product-scope"不做什么"→外部系统(京东支付/ERP/权益中心/京豆账本)是否在 BRD 点名
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance-F-越界依赖
  legacy_type: case
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 触发：需求动作的执行方不是积分商城；查法：拆需求动作→对照 cross-calls 依赖表 + XM-1~9 + product-scope"不做什么"→外部系统(京东支付/ERP/权益中心/京豆账本)是否在 BRD 点名
code_refs: []
gaps:
- 结果
---

# F-越界依赖（破坏半径★★★★★）

## 背景
来源：`domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单`

触发：需求动作的执行方不是积分商城；查法：拆需求动作→对照 cross-calls 依赖表 + XM-1~9 + product-scope"不做什么"→外部系统(京东支付/ERP/权益中心/京豆账本)是否在 BRD 点名

## 做法
| F-越界依赖 | 需求动作的执行方不是积分商城 | ★★★★★ | 拆需求动作→对照 cross-calls 依赖表 + **XM-1~9** + product-scope"不做什么"→外部系统(京东支付/ERP/权益中心/京豆账本)是否在 BRD 点名 | 意图问业务方"这环节预期由哪个团队/系统负责？" |

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
