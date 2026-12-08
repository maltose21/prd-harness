---
schema_version: 1
id: SEP-RULE-007
type: business-rule
title: B-JD-07 pageSize>50 返回新错误6110；同页按…
domain: finance
tags:
- B-JD-07
- jd-sep
- business-rule
- 代码同步
- finance
summary: pageSize>50 返回新错误6110；同页按 businessType+categoryId 缓存类目，优惠券扩展查询保留。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L321-L321
- applications/ware-stock/knowledge/business-rules.md#L44-L44
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-07
  repo: jd-sep
  commit:
  - 49be2b9053
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: pageSize>50 返回新错误6110；同页按 businessType+categoryId 缓存类目，优惠券扩展查询保留。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-07
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/WareCommonQueryListHandler.java:50-51
- jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/WareCommonQueryListHandler.java:68-70
- jd-sep/jd-sep-shop-api/src/main/java/com/jd/sep/api/shop/enums/ShopResponseEnum.java:170
gaps:
- 动作
---

# B-JD-07 pageSize>50 返回新错误6110；同页按…

## 定义
pageSize>50 返回新错误6110；同页按 businessType+categoryId 缓存类目，优惠券扩展查询保留。

## 结构
pageSize>50 返回新错误6110；同页按 businessType+categoryId 缓存类目，优惠券扩展查询保留。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L321-L321` |
