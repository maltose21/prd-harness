---
schema_version: 1
id: WARESTOCK-RULE-028
type: business-rule
title: 定时追加库存任务 — 失败单条重试（B-JD-02）
domain: ware-stock
tags:
- 商品库存
- 仅失败任务可通过条件更新抢占为执行中
- 再复用原执行链路补库存
- 返回最新状态
- 实际追加量和失败原因
- ware-stock
- ware-stock-business-rules-028
summary: 仅失败任务可通过条件更新抢占为执行中，再复用原执行链路补库存；返回最新状态、实际追加量和失败原因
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
  legacy_id: ware-stock-business-rules-028
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 41
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 仅失败任务可通过条件更新抢占为执行中，再复用原执行链路补库存；返回最新状态、实际追加量和失败原因
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存任务 — 失败单条重试（B-JD-02）

## 定义
仅失败任务可通过条件更新抢占为执行中，再复用原执行链路补库存；返回最新状态、实际追加量和失败原因

## 结构
| 定时追加库存任务 — 失败单条重试（B-JD-02） | 仅失败任务可通过条件更新抢占为执行中，再复用原执行链路补库存；返回最新状态、实际追加量和失败原因 | `[arch:jd-sep]` | [from:代码] jd-sep @ `810829dac3`,`77437dc086` `ActivityWareController.java:285-292`；`ActivityWareInventoryServiceImpl.java:114-140` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
