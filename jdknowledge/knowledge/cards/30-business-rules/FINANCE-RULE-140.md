---
schema_version: 1
id: FINANCE-RULE-140
type: business-rule
title: 新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金…
domain: finance
tags:
- 新版退货冲正与退款任务同构
- 需要按未退回明细计算并写入冲正/过期金额
- 预期计算和实际退还必须同序
- 回滚
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金额，预期计算和实际退还必须同序
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R009
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle
  source: TRD-批次3
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次3-marketingbeans
  conclusion: 新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金额，预期计算和实际退还必须同序
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金…

## 定义
新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金额，预期计算和实际退还必须同序

## 结构
- [marketingbeans-R009] `SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle`：新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金额，预期计算和实际退还必须同序(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans` |
