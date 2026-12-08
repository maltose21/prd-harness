---
schema_version: 1
id: SEP-RULE-002
type: business-rule
title: B-JD-02 新增失败任务单条重试；仅 Fail 可条件更新为 …
domain: finance
tags:
- B-JD-02
- jd-sep
- business-rule
- 代码同步
- finance
summary: 新增失败任务单条重试；仅 Fail 可条件更新为 Processing 独占执行，复用 worker 链路并返回最新状态、实际量和失败原因。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L306-L306
- applications/ware-stock/knowledge/responsibilities.md#L31-L31
- applications/ware-stock/knowledge/business-rules.md#L41-L41
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-02
  repo: jd-sep
  commit:
  - 810829dac3
  - 77437dc086
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增失败任务单条重试；仅 Fail 可条件更新为 Processing 独占执行，复用 worker 链路并返回最新状态、实际量和失败原因。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-web-shop/src/main/java/com/jd/sep/shop/controller/gw/ActivityWareController.java:285-292
- jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:114-140
gaps:
- 动作
---

# B-JD-02 新增失败任务单条重试；仅 Fail 可条件更新为 …

## 定义
新增失败任务单条重试；仅 Fail 可条件更新为 Processing 独占执行，复用 worker 链路并返回最新状态、实际量和失败原因。

## 结构
新增失败任务单条重试；仅 Fail 可条件更新为 Processing 独占执行，复用 worker 链路并返回最新状态、实际量和失败原因。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L306-L306` |
