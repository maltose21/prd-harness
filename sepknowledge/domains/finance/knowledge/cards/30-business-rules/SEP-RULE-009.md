---
schema_version: 1
id: SEP-RULE-009
type: business-rule
title: B-JD-09 批内按 activityId+wareBusine…
domain: finance
tags:
- B-JD-09
- jd-sep
- business-rule
- 代码同步
- finance
summary: 批内按 activityId+wareBusinessId+yn 留最后一条；重试10次、NOOP不重复写；版本冲突告警后视为成功，商品不存在跳过。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L327-L327
- applications/ware-stock/knowledge/common-risks.md#L36-L36
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-09
  repo: jd-sep
  commit:
  - 68e850b9a5
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 批内按 activityId+wareBusinessId+yn 留最后一条；重试10次、NOOP不重复写；版本冲突告警后视为成功，商品不存在跳过。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-09
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ActivityWareEsSyncHandler.java:48-67
- jd-sep/jd-sep-es/src/main/java/com/jd/sep/es/service/impl/ActivityWareEsServiceImpl.java:396-421
gaps:
- 动作
---

# B-JD-09 批内按 activityId+wareBusine…

## 定义
批内按 activityId+wareBusinessId+yn 留最后一条；重试10次、NOOP不重复写；版本冲突告警后视为成功，商品不存在跳过。

## 结构
批内按 activityId+wareBusinessId+yn 留最后一条；重试10次、NOOP不重复写；版本冲突告警后视为成功，商品不存在跳过。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L327-L327` |
