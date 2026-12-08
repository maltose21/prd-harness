---
schema_version: 1
id: JOBS-RULE-109
type: business-rule
title: 失败过期扣减有重试任务，不能把首次失败当终态
domain: jobs
tags:
- 失败过期扣减有重试任务
- 不能把首次失败当终态
- 余额
- 台账
- 明细
- 流水
- 查询
- balance
summary: 失败过期扣减有重试任务，不能把首次失败当终态
confidence: tentative
source_refs:
- applications/points-expire/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire-R005
  legacy_type: rule
  legacy_path: applications/points-expire/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: UserExpireBeansRetryDeductTaskServiceImpl.retryDeductUserExpireBeansTask
  source: code
  repo: points-expire
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 失败过期扣减有重试任务，不能把首次失败当终态
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 失败过期扣减有重试任务，不能把首次失败当终态

## 定义
失败过期扣减有重试任务，不能把首次失败当终态

## 结构
- [points-expire-R005] `UserExpireBeansRetryDeductTaskServiceImpl.retryDeductUserExpireBeansTask`：失败过期扣减有重试任务，不能把首次失败当终态(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/business-rules.md#业务规则要点` |
