---
schema_version: 1
id: SEP-INT-008
type: integration
title: F-C-06 returnUrl 优先；补 exchangeSco…
domain: finance
tags:
- F-C-06
- jdreact-jsbundle-JDReactSEP
- integration
- 代码同步
- finance
summary: returnUrl 优先；补 exchangeScore/linePrice/categoryId/provinceId/cityId/orderId/skuId/exchangeId/exchangeTime，已有同名参数不覆盖；无
  returnUrl 的 PLUS 成功页也补齐。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md#L113-L113
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-C-06
  repo: jdreact-jsbundle-JDReactSEP
  commit:
  - 0639686
  source_type: code
  upstream: jdreact-jsbundle-JDReactSEP
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-C-06
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/Settlement/ErpSettlement.js:990-1001
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/Settlement/ErpSettlement.js:1205-1271
gaps:
- 动作
---

# F-C-06 returnUrl 优先；补 exchangeSco…

## 定义
returnUrl 优先；补 exchangeScore/linePrice/categoryId/provinceId/cityId/orderId/skuId/exchangeId/exchangeTime，已有同名参数不覆盖；无 returnUrl 的 PLUS 成功页也补齐。

## 结构
returnUrl 优先；补 exchangeScore/linePrice/categoryId/provinceId/cityId/orderId/skuId/exchangeId/exchangeTime，已有同名参数不覆盖；无 returnUrl 的 PLUS 成功页也补齐。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md#L113-L113` |
