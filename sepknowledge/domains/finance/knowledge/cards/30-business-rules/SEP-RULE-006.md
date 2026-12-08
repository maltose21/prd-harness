---
schema_version: 1
id: SEP-RULE-006
type: business-rule
title: B-JD-06 API 模型携带 extInfo；编辑开关 nul…
domain: finance
tags:
- B-JD-06
- jd-sep
- business-rule
- 代码同步
- finance
summary: API 模型携带 extInfo；编辑开关 null 不动、开启保留、明确关闭删除 exchangeRestriction，空输入也写空对象防残留，其他 key 保留。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jd-sep.md#L318-L318
- applications/exchange/knowledge/business-rules.md#L177-L177
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JD-06
  repo: jd-sep
  commit:
  - 518a79b2dc
  - b106c037f8
  - 6afdc21249
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: API 模型携带 extInfo；编辑开关 null 不动、开启保留、明确关闭删除 exchangeRestriction，空输入也写空对象防残留，其他 key 保留。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JD-06
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jd-sep/jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:516-548
- jd-sep/jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:326-329
gaps:
- 动作
---

# B-JD-06 API 模型携带 extInfo；编辑开关 nul…

## 定义
API 模型携带 extInfo；编辑开关 null 不动、开启保留、明确关闭删除 exchangeRestriction，空输入也写空对象防残留，其他 key 保留。

## 结构
API 模型携带 extInfo；编辑开关 null 不动、开启保留、明确关闭删除 exchangeRestriction，空输入也写空对象防残留，其他 key 保留。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jd-sep.md#L318-L318` |
