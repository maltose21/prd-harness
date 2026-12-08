---
schema_version: 1
id: SEP-INT-005
type: integration
title: F-C-03 needReinForce=true，提单生成 h5…
domain: finance
tags:
- F-C-03
- jdreact-jsbundle-JDReactSEP
- integration
- 代码同步
- finance
summary: needReinForce=true，提单生成 h5st；保留 scval=businessType。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/index.md#L18-L18
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/product-detail.md#L112-L112
- domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md#L145-L145
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  candidate_id: F-C-03
  repo: jdreact-jsbundle-JDReactSEP
  commit:
  - 878bc54
  source_type: code
  upstream: jdreact-jsbundle-JDReactSEP
  downstream: 见原文
  sink_flag: 待确认
  legacy_id: F-C-03
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/service/api.js:26-30
- jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/service/index.js:52-65
gaps:
- 动作
---

# F-C-03 needReinForce=true，提单生成 h5…

## 定义
needReinForce=true，提单生成 h5st；保留 scval=businessType。

## 结构
needReinForce=true，提单生成 h5st；保留 scval=businessType。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/frontend-context/jdreact-client/index.md#L18-L18` |
