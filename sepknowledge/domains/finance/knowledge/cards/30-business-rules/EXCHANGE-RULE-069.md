---
schema_version: 1
id: EXCHANGE-RULE-069
type: business-rule
title: 兑换能力整体
domain: exchange
tags:
- 兑换
- exchange
- exchange-responsibilities-008
summary: 兑换能力整体 [arch:multi] 入口与老链路在 jd-sep、新链路在 fin-point-mall、积分余额账本在京豆中台（账本 jingbean-core + 门面 jifen-soa）
confidence: tentative
source_refs:
- applications/exchange/knowledge/responsibilities.md#系统归属（按能力行内标注）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-responsibilities-008
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/responsibilities.md
  legacy_line: 27
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  arch: multi
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: 兑换能力整体 [arch:multi] 入口与老链路在 jd-sep、新链路在 fin-point-mall、积分余额账本在京豆中台（账本 jingbean-core + 门面 jifen-soa）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换能力整体

## 定义
兑换能力整体 [arch:multi] 入口与老链路在 jd-sep、新链路在 fin-point-mall、积分余额账本在京豆中台（账本 jingbean-core + 门面 jifen-soa）

## 结构
| 兑换能力整体 | `[arch:multi]` | 入口与老链路在 jd-sep、新链路在 fin-point-mall、积分余额账本在京豆中台（账本 jingbean-core + 门面 jifen-soa） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
