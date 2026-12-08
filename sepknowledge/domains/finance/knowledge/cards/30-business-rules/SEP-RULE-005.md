---
schema_version: 1
id: SEP-RULE-005
type: business-rule
title: B-JD-05 商品不存在时任务明确失败并写原因；失败统一回写 a…
domain: finance
tags:
- B-JD-05
- jd-sep
- business-rule
- 代码同步
- finance
summary: 商品不存在时任务明确失败并写原因；失败统一回写 actualStock=0，重试异常不会滞留 Processing。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L315-L315
- applications/ware-stock/knowledge/common-risks.md#L35-L35
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-05
  repo: jd-sep
  commit:
  - 77437dc086
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 商品不存在时任务明确失败并写原因；失败统一回写 actualStock=0，重试异常不会滞留 Processing。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-05
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:273-281
- jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:291-310
gaps:
- 动作
---

# B-JD-05 商品不存在时任务明确失败并写原因；失败统一回写 a…

## 定义
商品不存在时任务明确失败并写原因；失败统一回写 actualStock=0，重试异常不会滞留 Processing。

## 结构
商品不存在时任务明确失败并写原因；失败统一回写 actualStock=0，重试异常不会滞留 Processing。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L315-L315` |
