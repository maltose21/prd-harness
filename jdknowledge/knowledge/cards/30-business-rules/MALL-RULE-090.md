---
schema_version: 1
id: MALL-RULE-090
type: business-rule
title: point-shop-sep · common-risks · 易…
domain: mall
tags:
- common-risks
- 易错点
- mall
- point-shop-sep:common-risks#易错点
summary: 易错点 - ScoreExchangeProviderServiceImpl.exchangeOperateAsync ：异步通兑存在延迟订单，PRD 需写查询与补偿。 - ScoreOperateRpcServiceImpl.rollBackScore
  ：回滚方向由 operateType 决定，传错会资损。 -…
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep:common-risks#易错点
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - ScoreExchangeProviderServiceImpl.exchangeOperateAsync ：异步通兑存在延迟订单，PRD 需写查询与补偿。 - ScoreOperateRpcServiceImpl.rollBackScore
    ：回滚方向由 operateType 决定，传错会资损。 -…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · common-risks · 易…

## 定义
易错点 - ScoreExchangeProviderServiceImpl.exchangeOperateAsync ：异步通兑存在延迟订单，PRD 需写查询与补偿。 - ScoreOperateRpcServiceImpl.rollBackScore ：回滚方向由 operateType 决定，传错会资损。 -…

## 结构
#### 易错点

- `ScoreExchangeProviderServiceImpl.exchangeOperateAsync`：异步通兑存在延迟订单，PRD 需写查询与补偿。
- `ScoreOperateRpcServiceImpl.rollBackScore`：回滚方向由 operateType 决定，传错会资损。
- `ExportApiController.queryUserInfoByPhoneNum`：手机号查用户涉及隐私授权和脱敏。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/common-risks.md#易错点` |
