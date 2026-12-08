---
schema_version: 1
id: FINANCE-RULE-504
type: business-rule
title: 6052 成本分摊基准金额不得低于兑换价
domain: finance
tags:
- '6052'
- 成本分摊基准金额不得低于兑换价
- 业务组活动商品新增
- 编辑
- 基准金额
- finance
- finance-EC-6052-L610
summary: 成本分摊基准金额不得低于兑换价｜用户提示：B+ 业务组活动商品新增/编辑，基准金额 < 兑换价（2026-09 新增）
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-6052-L610
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 610
  legacy_end_line: 610
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 活动商品库存归还（release 2026-06-12 新增功能）
  conclusion: 成本分摊基准金额不得低于兑换价｜用户提示：B+ 业务组活动商品新增/编辑，基准金额 < 兑换价（2026-09 新增）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 6052 成本分摊基准金额不得低于兑换价

## 定义
成本分摊基准金额不得低于兑换价｜用户提示：B+ 业务组活动商品新增/编辑，基准金额 < 兑换价（2026-09 新增）

## 结构
| 6052 | 成本分摊基准金额不得低于兑换价 | B+ 业务组活动商品新增/编辑，基准金额 < 兑换价（2026-09 新增）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）` |
