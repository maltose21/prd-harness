---
schema_version: 1
id: WARESTOCK-RULE-020
type: business-rule
title: 定时追加库存任务 — 批量创建（2026-10 上线）
domain: ware-stock
tags:
- 商品库存
- 商家可一次提交一套规则
- 多商品
- 日期范围
- 每日时刻
- 每商品每日追加量
- ware-stock
- ware-stock-business-rules-020
summary: 商家可一次提交一套规则（多商品 × 日期范围 × 每日时刻 × 每商品每日追加量）批量创建定时追加任务。上限：商品 100 个 / 日期范围 30 自然日 / 每天 2 个时刻（不可重复）/ 追加量 1~99999999。同一请求重复提交有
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
  legacy_id: ware-stock-business-rules-020
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 33
  legacy_end_line: 33
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 商家可一次提交一套规则（多商品 × 日期范围 × 每日时刻 × 每商品每日追加量）批量创建定时追加任务。上限：商品 100 个 / 日期范围 30 自然日 / 每天 2 个时刻（不可重复）/ 追加量 1~99999999。同一请求重复提交有
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存任务 — 批量创建（2026-10 上线）

## 定义
商家可一次提交一套规则（多商品 × 日期范围 × 每日时刻 × 每商品每日追加量）批量创建定时追加任务。上限：商品 100 个 / 日期范围 30 自然日 / 每天 2 个时刻（不可重复）/ 追加量 1~99999999。同一请求重复提交有

## 结构
| 定时追加库存任务 — 批量创建（2026-10 上线） | 商家可一次提交一套规则（多商品 × 日期范围 × 每日时刻 × 每商品每日追加量）批量创建定时追加任务。上限：商品 100 个 / 日期范围 30 自然日 / 每天 2 个时刻（不可重复）/ 追加量 1~99999999。同一请求重复提交有查重保护（约 1 分钟内同请求视为重复拒绝） | `[arch:jd-sep]` | [from:代码 2026-11-03 sync] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
