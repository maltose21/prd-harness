---
schema_version: 1
id: FINANCE-RULE-146
type: business-rule
title: 历史流水查询依赖历史库count能力，GetConnectionT…
domain: finance
tags:
- 历史流水查询依赖历史库count能力
- GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示
- PRD需写明查询降级或重试口径
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
summary: 历史流水查询依赖历史库count能力，GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示，PRD需写明查询降级或重试口径
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R014
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: HistoryDataDaoImpl.getCustomerTransDetailCount
  source: TRD-批次4
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次4-marketingbeans
  conclusion: 历史流水查询依赖历史库count能力，GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示，PRD需写明查询降级或重试口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 历史流水查询依赖历史库count能力，GetConnectionT…

## 定义
历史流水查询依赖历史库count能力，GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示，PRD需写明查询降级或重试口径

## 结构
- [marketingbeans-R014] `HistoryDataDaoImpl.getCustomerTransDetailCount`：历史流水查询依赖历史库count能力，GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示，PRD需写明查询降级或重试口径(来源:TRD-2025-Q1-16-台账连接超时,代码已验证HistoryDataDaoImpl.getCustomerTransDetailCount,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans` |
