---
schema_version: 1
id: JOBS-RULE-010
type: business-rule
title: 过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当…
domain: jobs
tags:
- 过期扣除执行前必须先明确批次库位
- 酒行/PLUS等场景不能直接按当前余额全量扣除
- 台账
- 明细
- 流水
- 查询
- expire
- balance
summary: 过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount-R007
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasAction.deductExpireData
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: rule
  trigger: TRD-批次5-jbeanAccount
  conclusion: 过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当…

## 定义
过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除

## 结构
- [jbeanAccount-R007] `ExpireJpeasAction.deductExpireData`:过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.deductExpireData,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount` |
