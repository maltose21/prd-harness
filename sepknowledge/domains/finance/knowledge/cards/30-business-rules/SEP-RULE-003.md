---
schema_version: 1
id: SEP-RULE-003
type: business-rule
title: B-JD-03 新增 Processing/Success/Fai…
domain: finance
tags:
- B-JD-03
- jd-sep
- business-rule
- 代码同步
- finance
summary: 新增 Processing/Success/Fail 状态筛选，非法值拒绝；分页补商品信息时按 ids 数量设置 pageSize。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L309-L309
- applications/ware-stock/knowledge/business-rules.md#L42-L42
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-03
  repo: jd-sep
  commit:
  - 810829dac3
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增 Processing/Success/Fail 状态筛选，非法值拒绝；分页补商品信息时按 ids 数量设置 pageSize。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-03
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:66
- jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:99-120
- jd-sep/jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:311-318
- jd-sep/jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:334-341
gaps:
- 动作
---

# B-JD-03 新增 Processing/Success/Fai…

## 定义
新增 Processing/Success/Fail 状态筛选，非法值拒绝；分页补商品信息时按 ids 数量设置 pageSize。

## 结构
新增 Processing/Success/Fail 状态筛选，非法值拒绝；分页补商品信息时按 ids 数量设置 pageSize。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L309-L309` |
