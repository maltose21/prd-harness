---
schema_version: 1
id: FINANCE-RULE-505
type: business-rule
title: 6053 分摊金额总额与优惠金额不一致，请核对
domain: finance
tags:
- '6053'
- 分摊金额总额与优惠金额不一致
- 请核对
- 业务组
- 兑换价
- finance
- finance-EC-6053-L611
summary: 分摊金额总额与优惠金额不一致，请核对｜用户提示：B+ 业务组，兑换价+促销成本分摊各项之和 ≠ 基准金额（2026-09 新增）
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
  legacy_id: finance-EC-6053-L611
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 611
  legacy_end_line: 611
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 活动商品库存归还（release 2026-06-12 新增功能）
  conclusion: 分摊金额总额与优惠金额不一致，请核对｜用户提示：B+ 业务组，兑换价+促销成本分摊各项之和 ≠ 基准金额（2026-09 新增）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 6053 分摊金额总额与优惠金额不一致，请核对

## 定义
分摊金额总额与优惠金额不一致，请核对｜用户提示：B+ 业务组，兑换价+促销成本分摊各项之和 ≠ 基准金额（2026-09 新增）

## 结构
| 6053 | 分摊金额总额与优惠金额不一致，请核对 | B+ 业务组，兑换价+促销成本分摊各项之和 ≠ 基准金额（2026-09 新增）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）` |
