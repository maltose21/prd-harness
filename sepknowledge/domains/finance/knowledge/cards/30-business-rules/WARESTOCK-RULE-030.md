---
schema_version: 1
id: WARESTOCK-RULE-030
type: business-rule
title: 定时追加库存任务 — 防重占用时机（B-JD-04）
domain: ware-stock
tags:
- 商品库存
- 活动
- 商品
- 时间窗等业务校验全部通过后才占用约
- '1'
- 分钟防重标识
- ware-stock
- ware-stock-business-rules-030
summary: 活动、商品、时间窗等业务校验全部通过后才占用约 1 分钟防重标识；校验失败后修改重提不会因前次失败被误报重复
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
  legacy_id: ware-stock-business-rules-030
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 活动、商品、时间窗等业务校验全部通过后才占用约 1 分钟防重标识；校验失败后修改重提不会因前次失败被误报重复
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存任务 — 防重占用时机（B-JD-04）

## 定义
活动、商品、时间窗等业务校验全部通过后才占用约 1 分钟防重标识；校验失败后修改重提不会因前次失败被误报重复

## 结构
| 定时追加库存任务 — 防重占用时机（B-JD-04） | 活动、商品、时间窗等业务校验全部通过后才占用约 1 分钟防重标识；校验失败后修改重提不会因前次失败被误报重复 | `[arch:jd-sep]` | [from:代码] jd-sep @ `77437dc086` `ActivityWareInventoryJobBatchAddHandler.java:72-88` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
