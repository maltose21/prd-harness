---
schema_version: 1
id: MALL-RULE-095
type: business-rule
title: point-shop-sep · data-model · TRD…
domain: mall
tags:
- data-model
- TRD-批次1-point-shop-sep
- mall
- point-shop-sep:data-model#TRD-批次1-point-shop-sep
summary: '[TRD-批次1-point-shop-sep] - ScorePointsParam.rollbackSecondBusinessId :积分回滚第二业务单号，支撑跨系统回滚追踪（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePointsParam）。
  - ScoreExchangeQu…'
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/data-model.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep:data-model#TRD-批次1-point-shop-sep
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/data-model.md
  legacy_line: 15
  legacy_end_line: 23
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: point-shop-sep
  rule_type: section
  trigger: TRD-批次1-point-shop-sep
  conclusion: '[TRD-批次1-point-shop-sep] - ScorePointsParam.rollbackSecondBusinessId :积分回滚第二业务单号，支撑跨系统回滚追踪（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePointsParam）。
    - ScoreExchangeQu…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · data-model · TRD…

## 定义
[TRD-批次1-point-shop-sep] - ScorePointsParam.rollbackSecondBusinessId :积分回滚第二业务单号，支撑跨系统回滚追踪（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePointsParam）。 - ScoreExchangeQu…

## 结构
#### [TRD-批次1-point-shop-sep]

- `ScorePointsParam.rollbackSecondBusinessId`:积分回滚第二业务单号，支撑跨系统回滚追踪（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePointsParam）。
- `ScoreExchangeQueryParamDto`:兑换记录分页查询入参，支撑新架构订单日志查询（来源:TRD-2025-Q3-7-新架构订单日志查询接口文档,代码已验证ScoreExchangeProviderServiceImpl.queryScoreExchangeList）。
- `ScoreExchangeDto`:通兑兑换记录返回对象，PRD需说明展示字段和状态口径（来源:TRD-2025-Q3-7-新架构订单日志查询接口文档,代码已验证ScoreExchangeProviderServiceImpl）。
- `ScoreChannel`:积分渠道对象，承载通兑平台渠道归属（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScoreChannelServiceImpl）。
- `ExchangeMonthBill`:通兑月账单对象，涉及结算/对账时需说明统计周期和金额口径（来源:TRD-2026-H1-1-京豆通结算xml,代码已验证ExchangeMonthBill）。
- `ScoreOperateTypeEnum`:积分操作方向枚举，回滚时需区分扣减和增加（来源:TRD-2025-Q4-更新库存幂等问题修复,代码已验证ScoreOperateRpcServiceImpl.rollBackScore）。
- `ScoreBasicsInfoParam`:外部积分基础信息参数，供应商适配时需明确pointsType、site、tenantId、businessGroup（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证PointsBeanFactory）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/data-model.md#TRD-批次1-point-shop-sep` |
