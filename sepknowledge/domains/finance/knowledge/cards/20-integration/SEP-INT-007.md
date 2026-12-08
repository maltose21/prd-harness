---
schema_version: 1
id: SEP-INT-007
type: integration
title: F-C-05 SepSettlement 读取并 decode r…
domain: finance
tags:
- F-C-05
- jdreact-jsbundle-JDReactSEP
- integration
- 代码同步
- finance
summary: SepSettlement 读取并 decode returnUrl，提单成功点兑换更多优先回跳；不扩展为所有商详入口。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md#L72-L72
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md#L94-L94
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-C-05
  repo: jdreact-jsbundle-JDReactSEP
  commit:
  - 965912e
  source_type: code
  upstream: jdreact-jsbundle-JDReactSEP
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-C-05
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/Settlement/SepSettlement.js:84-97
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/Settlement/SepSettlement.js:1075-1080
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/components/submitExchange.js:324-331
gaps:
- 动作
---

# F-C-05 SepSettlement 读取并 decode r…

## 定义
SepSettlement 读取并 decode returnUrl，提单成功点兑换更多优先回跳；不扩展为所有商详入口。

## 结构
SepSettlement 读取并 decode returnUrl，提单成功点兑换更多优先回跳；不扩展为所有商详入口。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md#L72-L72` |
