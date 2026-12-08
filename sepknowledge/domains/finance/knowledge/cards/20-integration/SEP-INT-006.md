---
schema_version: 1
id: SEP-INT-006
type: integration
title: F-C-04 同步写 localStorage；读取优先 loca…
domain: finance
tags:
- F-C-04
- jdreact-jsbundle-JDReactSEP
- integration
- 代码同步
- finance
summary: 同步写 localStorage；读取优先 localStorage，缺失回退 3AB9D23F7A4B3CSS 再回退原 cookie；表单 URL 参数也补 x-api-eid-token。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/index.md#L22-L22
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md#L113-L113
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md#L146-L146
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-C-04
  repo: jdreact-jsbundle-JDReactSEP
  commit:
  - 664bee5
  - f2d6644
  - 4c59e8f
  source_type: code
  upstream: jdreact-jsbundle-JDReactSEP
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-C-04
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/utils/index.js:489-503
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/service/index.js:82-100
- jdreact-jsbundle-JDReactSEP/web/index.tpl.vm:338-345
gaps:
- 动作
---

# F-C-04 同步写 localStorage；读取优先 loca…

## 定义
同步写 localStorage；读取优先 localStorage，缺失回退 3AB9D23F7A4B3CSS 再回退原 cookie；表单 URL 参数也补 x-api-eid-token。

## 结构
同步写 localStorage；读取优先 localStorage，缺失回退 3AB9D23F7A4B3CSS 再回退原 cookie；表单 URL 参数也补 x-api-eid-token。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/index.md#L22-L22` |
