---
schema_version: 1
id: FINANCE-RULE-160
type: business-rule
title: 英文流水文案表按int uservisibleinfo 0001到…
domain: finance
tags:
- 英文流水文案表按int_uservisibleinfo_0001到int_uservisibleinfo_0200分200张表
- 唯一键为pin+TransactionCode+language_type
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 英文流水文案表按 int uservisibleinfo 0001 到 int uservisibleinfo 0200 分200张表，唯一键为 pin+TransactionCode+language type ；补写/重放时必须保持同一交易、同一语言幂等
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次6-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R026
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 48
  legacy_end_line: 48
  last_verified_basis: legacy_last_verified
  code_anchor: TableGenerator.main
  source: TRD-批次6
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次6-marketingbeans
  conclusion: 英文流水文案表按 int uservisibleinfo 0001 到 int uservisibleinfo 0200 分200张表，唯一键为 pin+TransactionCode+language type ；补写/重放时必须保持同一交易、同一语言幂等
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 英文流水文案表按int uservisibleinfo 0001到…

## 定义
英文流水文案表按 int uservisibleinfo 0001 到 int uservisibleinfo 0200 分200张表，唯一键为 pin+TransactionCode+language type ；补写/重放时必须保持同一交易、同一语言幂等

## 结构
- [marketingbeans-R026] `TableGenerator.main`：英文流水文案表按`int_uservisibleinfo_0001`到`int_uservisibleinfo_0200`分200张表，唯一键为`pin+TransactionCode+language_type`；补写/重放时必须保持同一交易、同一语言幂等(来源:TRD-2025-Q3-1-app英文版其他资料,代码已验证TableGenerator,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次6-marketingbeans` |
