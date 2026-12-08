---
schema_version: 1
id: FINANCE-RULE-499
type: business-rule
title: error-codes · 第三部分：jd-sep（ShopRes…
domain: finance
tags:
- error-codes
- 第三部分：jd-sep（ShopResp
- finance
- finance:error-codes.md#第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）
summary: 第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 597
  legacy_end_line: 602
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）
  conclusion: 第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 第三部分：jd-sep（ShopRes…

## 定义
第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）

## 结构
#### 第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）

> 来源：[from:jd-sep代码] `jd-sep-shop-api/.../api/shop/enums/ShopResponseEnum.java`
> ⚠️ Shop 端独立错误码体系，仅在 jd-sep Shop 接口（`/api/`）中返回，与 SepFacadeResponseEnum 完全独立。
> 注：ShopResponseEnum 全量 100+ 条（商品/活动/返利/文章等后台运营场景），此处仅收录与近期代码变动相关的条目；全量清单待按需补充。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#第三部分：jd-sep（ShopResponseEnum，Shop 端错误码）` |
