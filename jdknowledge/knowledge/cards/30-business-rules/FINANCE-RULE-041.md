---
schema_version: 1
id: FINANCE-RULE-041
type: business-rule
title: 扣豆返回金额与流水明细
domain: finance
tags:
- 扣豆返回金额与流水明细
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 扣豆返回值需要包含普通豆金额、营销豆金额、交易流水号和创建时间，B商场回溯不可只依赖单一总金额
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#TRD-批次3-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R009
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanGeneralServiceImpl.buildConsumeResult
  source: TRD-批次3
  repo: jifen-soa
  rule_type: rule
  trigger: TRD-批次3-jifen-soa
  conclusion: 扣豆返回值需要包含普通豆金额、营销豆金额、交易流水号和创建时间，B商场回溯不可只依赖单一总金额
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣豆返回金额与流水明细

## 定义
扣豆返回值需要包含普通豆金额、营销豆金额、交易流水号和创建时间，B商场回溯不可只依赖单一总金额

## 结构
- [jifen-soa-R009] `JingBeanGeneralServiceImpl.buildConsumeResult`：扣豆返回值需要包含普通豆金额、营销豆金额、交易流水号和创建时间，B商场回溯不可只依赖单一总金额(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证JingBeanGeneralServiceImpl.buildConsumeResult,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#TRD-批次3-jifen-soa` |
