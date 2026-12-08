---
schema_version: 1
id: FINANCE-RULE-139
type: business-rule
title: 退款金额在未退回营销豆明细上逐条累加，取数顺序 id desc,c…
domain: finance
tags:
- 退款金额在未退回营销豆明细上逐条累加
- 取数顺序 id desc,create_time desc 实现有效期长先退（原 end_time desc,id 实现 bug 已修正）
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 退款金额在未退回营销豆明细上逐条累加，取数顺序为 id desc,create time desc （id 递增≈有效期由长到短，实现"有效期长先退"；原 end time desc,id 实现有 bug，desc 只作用于
  create time，2026-11 已修正）
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R008
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount
  source: TRD-批次3
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次3-marketingbeans
  conclusion: 退款金额在未退回营销豆明细上逐条累加，取数顺序为 id desc,create time desc （id 递增≈有效期由长到短，实现"有效期长先退"；原 end time desc,id 实现有 bug，desc
    只作用于 create time，2026-11 已修正）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款金额在未退回营销豆明细上逐条累加，取数顺序 id desc,c…

## 定义
退款金额在未退回营销豆明细上逐条累加，取数顺序为 id desc,create time desc （id 递增≈有效期由长到短，实现"有效期长先退"；原 end time desc,id 实现有 bug，desc 只作用于 create time，2026-11 已修正）

## 结构
- [marketingbeans-R008] `SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount`：退款金额在未退回营销豆明细上逐条累加，取数顺序为`id desc,create_time desc`（id 递增≈有效期由长到短，实现"有效期长先退"；原`end_time desc,id`实现有 bug，desc 只作用于 create_time，2026-11 已修正）(来源:TRD-2026-H2-18-退款退豆顺序优化+代码同步2026-11,代码已验证SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans` |
