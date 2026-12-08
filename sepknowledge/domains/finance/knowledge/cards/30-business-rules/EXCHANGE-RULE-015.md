---
schema_version: 1
id: EXCHANGE-RULE-015
type: business-rule
title: 五类权益兑换前置风控（2026-10 上线）
domain: exchange
tags:
- 兑换
- PLUS券包
- 京东寄件
- 京东健康问诊
- 京东读书
- 爱康体检五类权益的兑换前置校验接入营销风控
- exchange
- exchange-business-rules-015
summary: PLUS券包/京东寄件/京东健康问诊/京东读书/爱康体检五类权益的兑换前置校验接入营销风控：命中即拦截（统一文案不暴露"被风控"）；风控超时/异常一律放行不拦截；各类有独立降级开关（默认不降级=风控生效）与业务组白名单（默认仅生活服务包业务
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-015
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: PLUS券包/京东寄件/京东健康问诊/京东读书/爱康体检五类权益的兑换前置校验接入营销风控：命中即拦截（统一文案不暴露"被风控"）；风控超时/异常一律放行不拦截；各类有独立降级开关（默认不降级=风控生效）与业务组白名单（默认仅生活服务包业务
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 五类权益兑换前置风控（2026-10 上线）

## 定义
PLUS券包/京东寄件/京东健康问诊/京东读书/爱康体检五类权益的兑换前置校验接入营销风控：命中即拦截（统一文案不暴露"被风控"）；风控超时/异常一律放行不拦截；各类有独立降级开关（默认不降级=风控生效）与业务组白名单（默认仅生活服务包业务

## 结构
| 五类权益兑换前置风控（2026-10 上线） | PLUS券包/京东寄件/京东健康问诊/京东读书/爱康体检五类权益的兑换前置校验接入营销风控：命中即拦截（统一文案不暴露"被风控"）；**风控超时/异常一律放行不拦截**；各类有独立降级开关（默认不降级=风控生效）与业务组白名单（默认仅生活服务包业务组）；生活服务包非优惠券场景走专用风控通道 | `[arch:fin-point-mall]` | [from:代码 2026-11-03 sync] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |
