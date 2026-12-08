---
schema_version: 1
id: FINANCE-RULE-045
type: business-rule
title: jifen-soa · business-rules · TRD-…（2）
domain: finance
tags:
- business-rules
- TRD-批次5-jifen-soa
- finance
- jifen-soa:business-rules#TRD-批次5-jifen-soa
summary: '[TRD-批次5-jifen-soa] - [jifen-soa-R013] ExchangeJpeasFacadeImpl.exchange :积分转京豆对外入口接收兑换DTO后委托兑换服务处理，洗豆类PRD需写清clientId、businessId、pin和签名来源(来源:TRD-2025-Q1-10-积分转京…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#TRD-批次5-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:business-rules#TRD-批次5-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 28
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jifen-soa
  rule_type: section
  trigger: TRD-批次5-jifen-soa
  conclusion: '[TRD-批次5-jifen-soa] - [jifen-soa-R013] ExchangeJpeasFacadeImpl.exchange :积分转京豆对外入口接收兑换DTO后委托兑换服务处理，洗豆类PRD需写清clientId、businessId、pin和签名来源(来源:TRD-2025-Q1-10-积分转京…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · business-rules · TRD-…（2）

## 定义
[TRD-批次5-jifen-soa] - [jifen-soa-R013] ExchangeJpeasFacadeImpl.exchange :积分转京豆对外入口接收兑换DTO后委托兑换服务处理，洗豆类PRD需写清clientId、businessId、pin和签名来源(来源:TRD-2025-Q1-10-积分转京…

## 结构
#### [TRD-批次5-jifen-soa]

- [jifen-soa-R013] `ExchangeJpeasFacadeImpl.exchange`:积分转京豆对外入口接收兑换DTO后委托兑换服务处理，洗豆类PRD需写清clientId、businessId、pin和签名来源(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证ExchangeJpeasFacadeImpl.exchange,last_verified:2026-09-06)。
- [jifen-soa-R014] `ExchangeJpeasFacadeImpl.queryExchangeStatus`:兑换状态查询按clientId、businessId、key、signature校验调用方，不能把状态查询写成无需鉴权的公共能力(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证ExchangeJpeasFacadeImpl.queryExchangeStatus,last_verified:2026-09-06)。
- [jifen-soa-R015] `JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans`:过期提醒类查询覆盖从近期开口到年末的可过期京豆，推送策略不能只按单日余额判断(来源:TRD-2025-Q2-7-plus过期通知,代码已验证JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans,last_verified:2026-09-06)。
- [jifen-soa-R016] `JingBeanCommonRpcServiceImpl.detailBeans`:KSA等跨境流水查询需要走对外明细接口并保留分页信息，不能直接要求下游读取内部表(来源:TRD-其他-KSA,代码已验证JingBeanCommonRpcServiceImpl.detailBeans,last_verified:2026-09-06)。
- [jifen-soa-R017] `JingBeanQueryRpcServiceImpl.queryMarketingBeansSoonToExpire`:营销豆即将过期查询按pin和时间窗口返回明细，过期推送策略需基于时间范围而非总余额(来源:TRD-2025-Q2-7-plus过期通知,代码已验证JingBeanQueryRpcServiceImpl.queryMarketingBeansSoonToExpire,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#TRD-批次5-jifen-soa` |
