---
schema_version: 1
id: EXCHANGE-RULE-062
type: business-rule
title: 兑换入口 / 链路分流
domain: exchange
tags:
- 兑换
- exchange
- exchange-responsibilities-001
summary: 兑换入口 / 链路分流 [arch:jd-sep] 所有兑换请求统一从老架构核心服务的兑换入口进入，按活动商品的灰度白名单分流到老链路或新链路 [from:代码]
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
  legacy_id: exchange-responsibilities-001
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/responsibilities.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: 兑换入口 / 链路分流 [arch:jd-sep] 所有兑换请求统一从老架构核心服务的兑换入口进入，按活动商品的灰度白名单分流到老链路或新链路 [from:代码]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换入口 / 链路分流

## 定义
兑换入口 / 链路分流 [arch:jd-sep] 所有兑换请求统一从老架构核心服务的兑换入口进入，按活动商品的灰度白名单分流到老链路或新链路 [from:代码]

## 结构
| 兑换入口 / 链路分流 | `[arch:jd-sep]` | 所有兑换请求统一从老架构核心服务的兑换入口进入，按活动商品的灰度白名单分流到老链路或新链路 [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
