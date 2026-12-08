---
schema_version: 1
id: WARESTOCK-RULE-056
type: business-rule
title: 定时追加库存失败任务单条重试（B-JD-02）
domain: ware-stock
tags:
- 商品库存
- ware-stock
- ware-stock-responsibilities-012
summary: 定时追加库存失败任务单条重试（B-JD-02） [arch:jd-sep] 仅失败任务可条件抢占为执行中并复用原 worker 补库存；返回最新状态、实际追加量和失败原因。2026-12-08 代码增量 [from:代码] jd-sep
  @ 810829dac3 , 77437dc086 ActivityWareCo…
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/responsibilities.md#系统归属（按能力行内标注）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-responsibilities-012
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/responsibilities.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 系统归属（按能力行内标注）
  conclusion: 定时追加库存失败任务单条重试（B-JD-02） [arch:jd-sep] 仅失败任务可条件抢占为执行中并复用原 worker 补库存；返回最新状态、实际追加量和失败原因。2026-12-08 代码增量 [from:代码]
    jd-sep @ 810829dac3 , 77437dc086 ActivityWareCo…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存失败任务单条重试（B-JD-02）

## 定义
定时追加库存失败任务单条重试（B-JD-02） [arch:jd-sep] 仅失败任务可条件抢占为执行中并复用原 worker 补库存；返回最新状态、实际追加量和失败原因。2026-12-08 代码增量 [from:代码] jd-sep @ 810829dac3 , 77437dc086 ActivityWareCo…

## 结构
| 定时追加库存失败任务单条重试（B-JD-02） | `[arch:jd-sep]` | 仅失败任务可条件抢占为执行中并复用原 worker 补库存；返回最新状态、实际追加量和失败原因。2026-12-08 代码增量 [from:代码] jd-sep @ `810829dac3`,`77437dc086` `ActivityWareController.java:285-292`；`ActivityWareInventoryServiceImpl.java:114-140` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/responsibilities.md#系统归属（按能力行内标注）` |
