---
schema_version: 1
id: JOBS-RULE-014
type: business-rule
title: 失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径
domain: jobs
tags:
- 失败扣减批次可单独重跑
- 过期扣减PRD需保留失败清单和重试口径
- 余额
- 台账
- 明细
- 流水
- 查询
- expire
summary: 失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径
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
  legacy_id: jbeanAccount-R011
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasAction.failDeductExpireJpeas
  source: TRD-批次5
  repo: jbeanAccount
  rule_type: rule
  trigger: TRD-批次5-jbeanAccount
  conclusion: 失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径

## 定义
失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径

## 结构
- [jbeanAccount-R011] `ExpireJpeasAction.failDeductExpireJpeas`:失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.failDeductExpireJpeas,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#TRD-批次5-jbeanAccount` |
