---
schema_version: 1
id: JOBS-RULE-003
type: business-rule
title: 已扣过期京豆可回滚，但需要按原扣减批次处理
domain: jobs
tags:
- 已扣过期京豆可回滚
- 但需要按原扣减批次处理
- 余额
- 台账
- 明细
- 流水
- 查询
- expire
summary: 已扣过期京豆可回滚，但需要按原扣减批次处理
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount-R002
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireJpeasAction.rollbackeDeductExpireJpeas
  source: code
  repo: jbeanAccount
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 已扣过期京豆可回滚，但需要按原扣减批次处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 已扣过期京豆可回滚，但需要按原扣减批次处理

## 定义
已扣过期京豆可回滚，但需要按原扣减批次处理

## 结构
- [jbeanAccount-R002] `ExpireJpeasAction.rollbackeDeductExpireJpeas`：已扣过期京豆可回滚，但需要按原扣减批次处理(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#业务规则要点` |
