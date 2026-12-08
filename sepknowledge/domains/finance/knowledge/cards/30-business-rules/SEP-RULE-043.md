---
schema_version: 1
id: SEP-RULE-043
type: business-rule
title: B-NS-08 批次 SN=活动+批次+PIN+可选备注；成功/R…
domain: finance
tags:
- B-NS-08
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 批次 SN=活动+批次+PIN+可选备注；成功/REPEAT 回写成功，明确业务失败写原因，系统异常保留任务；失败重试成功可改成功并刷新批次计数。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L158-L158
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-08
  repo: newsoa.jpos
  commit:
  - 0173f9cf
  - 0802b8d3
  - 03e8fcc3
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 批次 SN=活动+批次+PIN+可选备注；成功/REPEAT 回写成功，明确业务失败写原因，系统异常保留任务；失败重试成功可改成功并刷新批次计数。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-08
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:212-249
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309-405
gaps:
- 动作
---

# B-NS-08 批次 SN=活动+批次+PIN+可选备注；成功/R…

## 定义
批次 SN=活动+批次+PIN+可选备注；成功/REPEAT 回写成功，明确业务失败写原因，系统异常保留任务；失败重试成功可改成功并刷新批次计数。

## 结构
批次 SN=活动+批次+PIN+可选备注；成功/REPEAT 回写成功，明确业务失败写原因，系统异常保留任务；失败重试成功可改成功并刷新批次计数。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L158-L158` |
